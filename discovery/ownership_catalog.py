"""Synthetic resource ownership, continuity handoff, and stale-review helpers.

Keeps Microsoft 365 permissions authoritative, rejects embedded document contents
or credentials, and demonstrates delegated least-privilege permission-denial handling
with mock Graph clients. Zero live tenant requests are performed.
"""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any, Mapping, Sequence

from graph_discovery import safe_link, write_catalog

PLATFORMS = ("SharePoint", "Teams")
KINDS = ("File", "Folder", "Channel", "Site", "List")
FORBIDDEN_CONTENT_KEYS = frozenset(
    {
        "content",
        "body",
        "document_body",
        "raw_bytes",
        "file_bytes",
        "token",
        "access_token",
        "secret",
    }
)


def _plain_key(key: Any) -> str:
    """Ignore case and separators, so accessToken and Access-Token count as access_token."""
    return str(key).lower().replace("_", "").replace("-", "").replace(" ", "")


SYNTHETIC_OWNERSHIP_CATALOG: list[dict[str, Any]] = [
    {
        "title": "New member onboarding guide",
        "platform": "SharePoint",
        "kind": "File",
        "path": "General / Onboarding / Handbook.pdf",
        "keywords": "onboarding welcome orientation handoff",
        "url": "https://example.sharepoint.com/sites/Northstar/Shared%20Documents/Handbook.pdf",
        "ownerRole": "Operations Coordinator",
        "handoffRole": "Deputy Operations Lead",
        "lastReviewed": "2026-11-20",
        "reviewCycleDays": 90,
    },
    {
        "title": "Annual continuity checklist",
        "platform": "SharePoint",
        "kind": "File",
        "path": "Operations / Continuity / Checklist.docx",
        "keywords": "continuity offline backup tabletop",
        "url": "https://example.sharepoint.com/sites/Northstar/Operations/Checklist.docx",
        "ownerRole": "Continuity Lead",
        "handoffRole": "Site Administrator",
        "lastReviewed": "2026-06-15",
        "reviewCycleDays": 90,
    },
    {
        "title": "Meeting minutes archive",
        "platform": "SharePoint",
        "kind": "Folder",
        "path": "General / Meetings / Minutes",
        "keywords": "minutes decisions agenda archive",
        "url": "https://example.sharepoint.com/sites/Northstar/Shared%20Documents/Minutes",
        "ownerRole": "Program Secretary",
        "handoffRole": "Operations Coordinator",
        "lastReviewed": "2026-10-05",
        "reviewCycleDays": 90,
    },
    {
        "title": "Equipment sign-out register",
        "platform": "SharePoint",
        "kind": "List",
        "path": "Operations / Equipment / Register",
        "keywords": "inventory loaners handoff return",
        "url": "https://example.sharepoint.com/sites/Northstar/Lists/Equipment",
        "ownerRole": "",
        "handoffRole": "Logistics Lead",
        "lastReviewed": "2026-07-01",
        "reviewCycleDays": 60,
    },
    {
        "title": "Safety quick-reference sheets",
        "platform": "SharePoint",
        "kind": "Folder",
        "path": "Operations / Safety / QuickRef",
        "keywords": "safety emergency checklist reference",
        "url": "https://example.sharepoint.com/sites/Northstar/Safety/QuickRef",
        "ownerRole": "Safety Officer",
        "handoffRole": "Deputy Safety Officer",
        "lastReviewed": "2026-12-01",
        "reviewCycleDays": 90,
    },
    {
        "title": "General announcements channel",
        "platform": "Teams",
        "kind": "Channel",
        "path": "Northstar Team / General",
        "keywords": "announcements notices schedule",
        "url": "https://teams.microsoft.com/l/channel/19%3Aexample-general%40thread.tacv2/General",
        "ownerRole": "Team Lead",
        "handoffRole": "Deputy Team Lead",
        "lastReviewed": "2026-12-10",
        "reviewCycleDays": 90,
    },
    {
        "title": "Technical handoff channel",
        "platform": "Teams",
        "kind": "Channel",
        "path": "Northstar Team / Technical Handoff",
        "keywords": "engineering testing handoff status",
        "url": "https://teams.microsoft.com/l/channel/19%3Aexample-tech%40thread.tacv2/Tech",
        "ownerRole": "Technical Lead",
        "handoffRole": "Systems Maintainer",
        "lastReviewed": "2026-08-01",
        "reviewCycleDays": 90,
    },
    {
        "title": "Operations workspace site",
        "platform": "SharePoint",
        "kind": "Site",
        "path": "Northstar / Operations",
        "keywords": "site hub procedures links",
        "url": "https://example.sharepoint.com/sites/Northstar",
        "ownerRole": "Site Administrator",
        "handoffRole": "IT Governance Contact",
        "lastReviewed": "2026-11-15",
        "reviewCycleDays": 180,
    },
]


def _parse_iso_date(value: str) -> dt.date:
    return dt.date.fromisoformat(value)


def validate_ownership_catalog(records: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Validate metadata-only catalog records without injecting absent optional keys."""
    if not isinstance(records, list) or len(records) > 10000:
        raise ValueError("Expected a list of at most 10,000 catalog records.")

    validated: list[dict[str, Any]] = []
    for idx, rec in enumerate(records, start=1):
        if not isinstance(rec, Mapping):
            raise ValueError(f"Record {idx} must be an object.")
        blocked = {_plain_key(key) for key in FORBIDDEN_CONTENT_KEYS}
        forbidden_present = {str(key) for key in rec if _plain_key(key) in blocked}
        if forbidden_present:
            raise ValueError(
                f"Record {idx} rejected: catalog must not include document contents or credentials "
                f"({', '.join(sorted(forbidden_present))})."
            )
        platform = rec.get("platform")
        kind = rec.get("kind")
        if platform not in PLATFORMS or kind not in KINDS:
            raise ValueError(f"Invalid platform or resource type in record {idx}.")

        out: dict[str, Any] = {}
        for key in ("title", "path", "keywords"):
            val = rec.get(key)
            if not isinstance(val, str) or len(val) > 2000 or (key == "title" and not val.strip()):
                raise ValueError(f"Invalid {key} in record {idx}.")
            out[key] = val

        url = rec.get("url")
        if not safe_link(url, platform):
            raise ValueError(f"Unsafe or unsupported link in record {idx}.")
        out["platform"] = platform
        out["kind"] = kind
        out["url"] = url

        for opt_str in ("ownerRole", "handoffRole"):
            if opt_str in rec:
                val = rec[opt_str]
                if not isinstance(val, str) or len(val) > 200:
                    raise ValueError(f"Invalid {opt_str} in record {idx}.")
                out[opt_str] = val

        if "lastReviewed" in rec:
            val = rec["lastReviewed"]
            if not isinstance(val, str) or len(val) != 10:
                raise ValueError(f"Invalid lastReviewed date in record {idx} (use YYYY-MM-DD).")
            try:
                _parse_iso_date(val)
            except ValueError as exc:
                raise ValueError(f"Invalid lastReviewed date in record {idx}: {exc}") from None
            out["lastReviewed"] = val

        if "reviewCycleDays" in rec:
            cycle = rec["reviewCycleDays"]
            if not isinstance(cycle, int) or isinstance(cycle, bool) or not (1 <= cycle <= 3650):
                raise ValueError(f"Invalid reviewCycleDays in record {idx} (expected 1..3650).")
            out["reviewCycleDays"] = cycle

        validated.append(out)
    return validated


def evaluate_stale_resources(
    records: Sequence[Mapping[str, Any]],
    *,
    reference_date: str | None = None,
    default_stale_days: int = 90,
) -> dict[str, Any]:
    """Identify stale, unreviewed, or ownerless resources using metadata only.

    Without a reference_date this uses today's date in UTC, like the navigator page.
    """
    validated = validate_ownership_catalog(list(records))
    ref = _parse_iso_date(reference_date) if reference_date else dt.datetime.now(dt.timezone.utc).date()

    findings: list[dict[str, Any]] = []
    stale_count = 0
    unowned_count = 0

    for rec in validated:
        owner = rec.get("ownerRole", "").strip()
        handoff = rec.get("handoffRole", "").strip() or "Unassigned"
        cycle = int(rec.get("reviewCycleDays", default_stale_days))
        last_str = rec.get("lastReviewed")

        reasons: list[str] = []
        days_since: int | None = None
        days_overdue = 0

        if not owner:
            reasons.append("missing_owner_role")
            unowned_count += 1
        if not last_str:
            reasons.append("never_reviewed")
            stale_count += 1
        else:
            days_since = (ref - _parse_iso_date(last_str)).days
            if days_since > cycle:
                reasons.append("review_overdue")
                days_overdue = days_since - cycle
                stale_count += 1
            elif days_since < -1:  # One day allows for time zones ahead of UTC.
                reasons.append("review_date_in_future")
                stale_count += 1

        if reasons:
            findings.append(
                {
                    "title": rec["title"],
                    "platform": rec["platform"],
                    "kind": rec["kind"],
                    "path": rec["path"],
                    "ownerRole": owner or None,
                    "handoffRole": handoff,
                    "lastReviewed": last_str,
                    "reviewCycleDays": cycle,
                    "daysSinceReview": days_since,
                    "daysOverdue": days_overdue,
                    "reasons": reasons,
                }
            )

    return {
        "referenceDate": ref.isoformat(),
        "defaultStaleDays": default_stale_days,
        "metadataOnly": True,
        "documentContentsCopied": False,
        "totalResources": len(validated),
        "staleOrUnreviewedCount": stale_count,
        "missingOwnerCount": unowned_count,
        "findings": findings,
    }


def export_stale_review_report(report: Mapping[str, Any], output_path: str | Path) -> Path:
    """Write a stale-review JSON report with restrictive mode and no-overwrite protection."""
    target = Path(output_path).expanduser().resolve()
    payload = (json.dumps(report, indent=2) + "\n").encode("utf-8")
    write_catalog(target, payload)
    return target


def discover_with_permission_boundaries(
    graph_client: Any,
    endpoints: Sequence[Mapping[str, str]],
) -> dict[str, Any]:
    """Run mock/delegated discovery and record HTTP 401/403 denials without bypassing auth."""
    discovered: list[dict[str, str]] = []
    denied: list[dict[str, str]] = []

    for spec in endpoints:
        ep_kind = str(spec.get("kind", "resource"))
        ep_path = str(spec.get("path", ""))
        label = str(spec.get("label", ep_kind))
        try:
            items = list(graph_client.collection(ep_path))
            for item in items:
                title = str(item.get("displayName") or item.get("name") or "Untitled")
                discovered.append({"label": label, "kind": ep_kind, "title": title})
        except RuntimeError as exc:
            msg = str(exc)
            if "HTTP 403" in msg or "HTTP 401" in msg:
                denied.append(
                    {
                        "label": label,
                        "kind": ep_kind,
                        "status": "denied_by_microsoft_permissions",
                        "reason": msg,
                    }
                )
            else:
                raise

    return {
        "discovered": discovered,
        "permission_denied": denied,
        "permissions_bypassed": False,
        "document_contents_read": False,
    }
