# Task management and Power Platform integration

Waypoint complements resource discovery with task preparation and access to Microsoft productivity tools.

## Available functionality

The [task workspace](../editions/organization/index.html) supports local task drafts, assignment roles, deadlines, recurring dates, status filtering and JSON export. Configure your own approved Power Apps, SharePoint Lists or Planner links to open those services. A local draft or link launch does not create a live Microsoft task.

## Microsoft Planner and Power Automate

For a connected deployment, a future direct task-submission adapter should allow an authorized user to select a plan, bucket, assignee, deadline and resource reference, review the task and submit it. Confirm creation only when Microsoft returns a successful result and task identifier.

Power Automate can support notifications, reminders, approvals and document workflows using tenant-managed connections. Deploy and validate flows within your own authorized environment. No live flow definitions or native Planner task creation are bundled or verified in the public build.

## Security

Keep task records, resource links, tenant settings and credentials private. Separate read-only navigation from write permissions, use least-privilege Microsoft Entra authorization, and never embed credentials or secret flow URLs in browser code. Validate inputs and handle retries without duplicate assignments.

## Microsoft documentation

- [Planner connector](https://learn.microsoft.com/en-us/connectors/planner/)
- [Create Planner task](https://learn.microsoft.com/en-us/graph/api/planner-post-tasks?view=graph-rest-1.0)
- [Microsoft To Do API](https://learn.microsoft.com/en-us/graph/api/resources/todo-overview?view=graph-rest-1.0)
