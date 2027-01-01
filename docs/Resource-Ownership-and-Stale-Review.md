# Resource Ownership and Stale Review Workflow

Waypoint indexes organizational resource links and metadata without copying document contents or bypassing Microsoft 365 permissions.

## Optional Ownership and Continuity Fields

Existing 6-field catalog records (`title`, `platform`, `kind`, `path`, `keywords`, `url`) continue to import and export identically. Optional continuity fields are preserved only when present in the input record:

- `ownerRole`: role title accountable for the resource (avoid personal email addresses or private identifiers in public examples).
- `handoffRole`: backup or receiving role during transitions.
- `lastReviewed`: ISO date (`YYYY-MM-DD`) of the most recent metadata check.
- `reviewCycleDays`: positive integer review interval (`1` to `3650`, default `90` days).

Records containing forbidden content or credential keys (`content`, `body`, `document_body`, `raw_bytes`, `file_bytes`, `token`, `access_token`, `secret`) are rejected, whatever their capital letters or separators (`accessToken` counts as `access_token`), in both `discovery/ownership_catalog.py` and `navigator/index.html`.

Both use the same review rules. A record needs a review when it was never reviewed, when the review is older than its cycle (90 days if none is set), or when the review date is more than one day in the future.

## Navigator Workflow

1. Open `navigator/index.html` in a browser (100% local, zero network requests).
2. Click **Load ownership & handoff demo** to explore 8 fictional SharePoint and Teams continuity records.
3. Filter via **Continuity review** (`All resources`, `Stale or unreviewed`, `Missing owner role`).
4. Click **Download stale review JSON** to export a metadata-only review summary (`metadataOnly: true`, `documentContentsCopied: false`).

## Delegated Least-Privilege Boundaries

`discovery/ownership_catalog.py` includes `discover_with_permission_boundaries(...)`, tested with mock Graph responses returning `HTTP 403` and `HTTP 401`. Denied endpoints are recorded as `denied_by_microsoft_permissions` without retrying via elevated scopes, copying content, or bypassing Microsoft authorization.

No live Microsoft 365 tenant calls were executed.
