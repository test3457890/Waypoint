# Architecture

Waypoint separates navigation and reusable workflows from organizational data.

- Navigator: standalone browser interface for local resource catalogs, search, filters and original Microsoft resource links.
- Discovery: optional Python utility using delegated Microsoft Graph permissions to generate a local catalog. Mock tests passed; live tenant testing remains outstanding.
- Task workspace: local draft, recurrence, status and export logic, with configurable external Microsoft service links.
- Workspace examples: isolated fictional-data examples for onboarding, project guidance, risks and training.

Resource catalogs and task exports may contain confidential metadata. Store them locally in approved locations and never commit them to public GitHub. Browser controls are not a substitute for Microsoft authorization.

For future live integrations, separate read-only discovery from authorized write operations. Use Entra ID, appropriate delegated scopes, tenant-managed Power Automate connections, explicit task submission and confirmation from the authoritative service. Never expose tokens or flow secrets in browser source.

See [task management integration](Task-Management-and-Power-Automate.md) for implementation boundaries.
