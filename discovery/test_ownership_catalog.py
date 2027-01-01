"""Unit tests for synthetic ownership catalog, stale review, and permission denials."""

from __future__ import annotations

import datetime as dt
import json
import os
import stat
import tempfile
import unittest
from pathlib import Path

from ownership_catalog import (
    SYNTHETIC_OWNERSHIP_CATALOG,
    discover_with_permission_boundaries,
    evaluate_stale_resources,
    export_stale_review_report,
    validate_ownership_catalog,
)


class _MockGraphClient:
    def __init__(self, mapping):
        self.mapping = mapping

    def collection(self, path):
        val = self.mapping[path]
        if isinstance(val, Exception):
            raise val
        return val


class OwnershipCatalogTests(unittest.TestCase):
    def test_default_date_is_today(self) -> None:
        today = dt.datetime.now(dt.timezone.utc).date()
        record = dict(SYNTHETIC_OWNERSHIP_CATALOG[0], lastReviewed=(today - dt.timedelta(days=91)).isoformat())
        report = evaluate_stale_resources([record])
        self.assertIn("review_overdue", report["findings"][0]["reasons"])
        self.assertGreaterEqual(report["referenceDate"], today.isoformat())

    def test_synthetic_catalog_validates_and_preserves_plain_records(self):
        validated = validate_ownership_catalog(SYNTHETIC_OWNERSHIP_CATALOG)
        self.assertEqual(len(validated), 8)

        plain = [
            {
                "title": "Team guide",
                "platform": "SharePoint",
                "kind": "File",
                "path": "General / Guides",
                "keywords": "guide",
                "url": "https://example.sharepoint.com/sites/Example/Guide.pdf",
            }
        ]
        self.assertEqual(validate_ownership_catalog(plain), plain)

    def test_rejects_document_contents_credentials_and_bad_links(self):
        base = dict(SYNTHETIC_OWNERSHIP_CATALOG[0])
        for bad_key in ("content", "body", "raw_bytes", "access_token", "secret", "Content", "accessToken", "ACCESS-TOKEN"):
            rec = dict(base)
            rec[bad_key] = "redacted-fixture"
            with self.subTest(bad_key=bad_key), self.assertRaisesRegex(ValueError, "must not include"):
                validate_ownership_catalog([rec])

        bad_url = dict(base, url="javascript:alert(1)")
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            validate_ownership_catalog([bad_url])

        bad_date = dict(base, lastReviewed="2026-13-45")
        with self.assertRaisesRegex(ValueError, "lastReviewed"):
            validate_ownership_catalog([bad_date])

    def test_future_review_date_needs_a_review(self):
        base = dict(SYNTHETIC_OWNERSHIP_CATALOG[0])
        def reasons(date):
            report = evaluate_stale_resources([dict(base, lastReviewed=date)], reference_date="2026-12-26")
            return [reason for item in report["findings"] for reason in item["reasons"]], report["staleOrUnreviewedCount"]
        self.assertEqual(reasons("2026-12-27"), ([], 0))
        self.assertEqual(reasons("2027-12-26"), (["review_date_in_future"], 1))

    def test_stale_and_unowned_evaluation_and_no_clobber_export(self):
        report = evaluate_stale_resources(
            SYNTHETIC_OWNERSHIP_CATALOG,
            reference_date="2026-12-26",
            default_stale_days=90,
        )
        self.assertTrue(report["metadataOnly"])
        self.assertFalse(report["documentContentsCopied"])
        self.assertEqual(report["totalResources"], 8)
        self.assertEqual(report["missingOwnerCount"], 1)
        self.assertGreaterEqual(report["staleOrUnreviewedCount"], 3)

        titles = {item["title"] for item in report["findings"]}
        self.assertIn("Annual continuity checklist", titles)
        self.assertIn("Equipment sign-out register", titles)
        self.assertIn("Technical handoff channel", titles)
        self.assertNotIn("Safety quick-reference sheets", titles)

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "stale-review.json"
            export_stale_review_report(report, out)
            self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["totalResources"], 8)
            if os.name == "posix":
                self.assertEqual(stat.S_IMODE(out.stat().st_mode) & 0o077, 0)
            with self.assertRaises(FileExistsError):
                export_stale_review_report(report, out)

    def test_delegated_permission_denial_does_not_bypass(self):
        client = _MockGraphClient(
            {
                "groups/allowed/sites": [{"displayName": "Public Ops Site"}],
                "groups/restricted/files": RuntimeError("Graph HTTP 403"),
                "groups/expired/channels": RuntimeError("Graph HTTP 401"),
            }
        )
        result = discover_with_permission_boundaries(
            client,
            [
                {"label": "Ops", "kind": "Site", "path": "groups/allowed/sites"},
                {"label": "Restricted", "kind": "File", "path": "groups/restricted/files"},
                {"label": "Expired", "kind": "Channel", "path": "groups/expired/channels"},
            ],
        )
        self.assertFalse(result["permissions_bypassed"])
        self.assertFalse(result["document_contents_read"])
        self.assertEqual(len(result["discovered"]), 1)
        self.assertEqual(len(result["permission_denied"]), 2)
        for item in result["permission_denied"]:
            self.assertEqual(item["status"], "denied_by_microsoft_permissions")


if __name__ == "__main__":
    unittest.main()
