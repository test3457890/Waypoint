# Task management and Power Platform integration

Waypoint aims to simplify navigation and team coordination across Microsoft 365. Resource discovery and task assignment should work together: users locate the relevant file, folder, channel, list or procedure and create a task referencing it.

## Integration status

The public navigator currently searches imported resource metadata and opens Microsoft links. The original organizational application includes task navigation and links to external records. Native task creation, task synchronization, Planner API access, Power Automate flows, Microsoft To Do and Power Apps integration are planned, not verified live features.

## Microsoft Planner

Target capabilities: select an authorized plan and bucket; create a task with title, description, assignees, priority, due date, checklist and resource links where supported; track status and completion; open the task in Planner. Use stable Microsoft Graph APIs or the supported Power Automate Planner connector. The connector supports basic plans; verify licensing, plan type and tenant policy before deployment.

## Power Automate

Proposed workflow: a coordinator prepares an assignment in Waypoint, reviews the target plan and assignees, confirms submission, and an authorized flow creates the Planner task. The flow returns the task identifier and outcome. Optional approved actions include Teams notifications, SharePoint list updates, deadline reminders and approvals. Do not expose HTTP trigger secrets in public HTML. Use an authenticated organizational integration and tenant-managed connections. Validate inputs, enforce authorization and prevent duplicate task creation on retries.

## Other Microsoft services

- Teams: optional notifications and links to channels and tasks.
- SharePoint and Lists: link procedures and documents to tasks; optionally track structured requests and approvals.
- Microsoft To Do: optional personal task views and synchronization; distinguish personal tasks from team assignments.
- Power Apps: optional tenant-managed forms for task intake and administrative workflows.
- Microsoft Graph: permission-aware resource discovery and supported Planner or To Do operations.

## Task assignment experience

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
