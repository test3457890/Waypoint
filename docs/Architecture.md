# Architecture

The recovered October 9, 2026 HTML snapshot contains embedded CSS, JavaScript and image assets. Organizational configuration and presentation are intertwined in that snapshot. Before public release, separate configuration from the application and replace internal links, real names, operational records and organization-specific artwork with synthetic fixtures or authorized assets.

The public build should have no required organizational credentials. Shared data integrations must enforce authorization in the external service or backend, not only in browser controls.

This is an initial source inspection, not a completed security or runtime audit.

## Target Microsoft 365 integration architecture

Separate the local resource catalog and read-only discovery from authenticated task-writing adapters. The planned Planner adapter creates tasks under authorized Microsoft permissions; a Power Automate adapter may trigger approved organizational workflows. Keep confidential configuration and secrets out of browser code and public GitHub. See [task management integration](Task-Management-and-Power-Automate.md). These adapters are not implemented or verified live.

## Recovered organizational implementation

The recovered October 9, 2026 organizational HTML contains a live Power Apps task-app launcher, officer task assignments, recurring duties, role filters, shared SharePoint task-list navigation, direct same-origin SharePoint REST task loading and saving, and local draft/export fallback. Its embedded instructions report successful task creation and editing in the owner session; this is historical evidence, not a fresh live test. Embedded workbook instructions describe Power Automate notification and document-generation actions against the online workbook, including an alert log and duplicate-alert suppression. Actual deployed flow definitions and run history have not been inspected. The recovered source contains a Planner-related document catalog entry but no confirmed native Planner task creation API or Planner connector. Public navigator currently lacks these organizational task integrations. Do not publish real tenant identifiers, private URLs, task records or organization-specific assets.
