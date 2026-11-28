# Task management and Power Platform integration

Waypoint aims to simplify navigation and team coordination across Microsoft 365. Resource discovery and task assignment should work together: users locate the relevant file, folder, channel, list or procedure and create a task referencing it.

## Integration status: existing organizational edition and public migration

The recovered October 9, 2026 organizational HTML contains a live Power Apps task-app launcher, officer task assignments, recurring duties, role filters, shared SharePoint task-list navigation, direct same-origin SharePoint REST task loading and saving, and local draft/export fallback. Its embedded instructions report successful task creation and editing in the owner session; this is historical evidence, not a fresh live test. Embedded workbook instructions describe Power Automate notification and document-generation actions against the online workbook, including an alert log and duplicate-alert suppression. Actual deployed flow definitions and run history have not been inspected. The recovered source contains a Planner-related document catalog entry but no confirmed native Planner task creation API or Planner connector. Public navigator currently lacks these organizational task integrations. Do not publish real tenant identifiers, private URLs, task records or organization-specific assets.

## Microsoft Planner (separate integration, not confirmed)

Target capabilities: select an authorized plan and bucket; create a task with title, description, assignees, priority, due date, checklist and resource links where supported; track status and completion; open the task in Planner. Use stable Microsoft Graph APIs or the supported Power Automate Planner connector. The connector supports basic plans; verify licensing, plan type and tenant policy before deployment.

## Power Automate

Original workbook documentation describes alert tracking and document generation in the online environment. Recover the existing authorized flow definitions and test them before porting; do not replace them unnecessarily. For a separate Planner integration, a proposed workflow is: a coordinator prepares an assignment in Waypoint, reviews the target plan and assignees, confirms submission, and an authorized flow creates the Planner task. The flow returns the task identifier and outcome. Optional approved actions include Teams notifications, SharePoint list updates, deadline reminders and approvals. Do not expose HTTP trigger secrets in public HTML. Use an authenticated organizational integration and tenant-managed connections. Validate inputs, enforce authorization and prevent duplicate task creation on retries.

## Other Microsoft services

- Teams: optional notifications and links to channels and tasks.
- SharePoint and Lists: link procedures and documents to tasks; optionally track structured requests and approvals.
- Microsoft To Do: optional personal task views and synchronization; distinguish personal tasks from team assignments.
- Power Apps: existing organizational task-app launcher and historically reported owner-session create/edit workflow; public tenant configuration and validation pending.
- Microsoft Graph: permission-aware resource discovery and supported Planner or To Do operations.

## Target public task assignment experience

1. Find a resource in Waypoint.
2. Select Create task, enter title and instructions, choose an authorized plan, assignee and due date, and attach the resource reference.
3. Review the proposed assignment and explicitly submit.
4. Show success only after Microsoft confirms creation; retain the task ID and link.
5. Display progress from the authoritative service when synchronization is enabled.

## Security and deployment

Use Microsoft Entra ID and least-privilege scopes appropriate to the selected operation. Obtain required tenant consent. Never collect passwords or store secrets in client-side HTML. Do not bypass Microsoft access controls. Separate read-only navigation from task-writing permissions. Use fictional data for public demos. Record errors without exposing tokens or confidential data. Verify live flows only in an authorized test tenant before release.

## Official Microsoft references

- [Planner connector](https://learn.microsoft.com/en-us/connectors/planner/)
- [Create Planner task](https://learn.microsoft.com/en-us/graph/api/planner-post-tasks?view=graph-rest-1.0)
- [Planner in Teams](https://learn.microsoft.com/en-us/microsoftteams/manage-planner-app)
- [Power Apps with Planner](https://learn.microsoft.com/en-us/power-apps/teams/integrate-planner)
- [Microsoft To Do API](https://learn.microsoft.com/en-us/graph/api/resources/todo-overview?view=graph-rest-1.0)
