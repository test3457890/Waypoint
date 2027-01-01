# Update Notes: Resource Ownership and Stale Review

Kept separate from `CHANGELOG.md` and `README.md` to avoid conflicting with open PR `#3` (`docs/standardize-update-history`).

## Unreleased (branch `feat/resource-ownership-and-stale-review`)

- Added `discovery/ownership_catalog.py` with 8 fictional ownership/handoff records, strict validation rejecting embedded document contents and credentials, stale/missing-owner review evaluation, `0o600` no-clobber export via `write_catalog`, and mock `HTTP 401`/`403` delegated permission-denial handling.
- Enhanced `navigator/index.html` with optional continuity metadata validation (preserving exact 6-field round-trips), accessible **Continuity review** filter, **Load ownership & handoff demo** button, **Download stale review JSON** export, and visible stale/unowned badges in light and dark themes.
- Added `discovery/test_ownership_catalog.py`, `docs/Resource-Ownership-and-Stale-Review.md`, and `docs/AI-HANDOFF.md`.
- Fixed the stale review check so it compares with today's date unless a date is given. It used a fixed date in December 2026 before, so later overdue reviews were missed.
- The catalog check and the navigator page now use the same review rules: records without review details need a review, and so do review dates more than one day in the future. Blocked content keys are refused in any spelling.
