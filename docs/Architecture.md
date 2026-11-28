# Architecture

The recovered October 9, 2026 HTML snapshot contains embedded CSS, JavaScript and image assets. Organizational configuration and presentation are intertwined in that snapshot. Before public release, separate configuration from the application and replace internal links, real names, operational records and organization-specific artwork with synthetic fixtures or authorized assets.

The public build should have no required organizational credentials. Shared data integrations must enforce authorization in the external service or backend, not only in browser controls.

This is an initial source inspection, not a completed security or runtime audit.

## Target Microsoft 365 integration architecture

Separate the local resource catalog and read-only discovery from authenticated task-writing adapters. The planned Planner adapter creates tasks under authorized Microsoft permissions; a Power Automate adapter may trigger approved organizational workflows. Keep confidential configuration and secrets out of browser code and public GitHub. See [task management integration](Task-Management-and-Power-Automate.md). These adapters are not implemented or verified live.
