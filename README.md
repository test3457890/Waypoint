# Waypoint

Find your way through Microsoft Teams and SharePoint.

Waypoint is a searchable navigation hub for teams that struggle to find files, folders, channels, sites, lists, procedures and project resources scattered across Microsoft 365. It organizes links, titles, paths and keywords into a single interface, without replacing Teams or SharePoint.

## Try the public navigator

[Download the repository ZIP](https://github.com/test3457890/Waypoint/archive/refs/heads/main.zip), extract it, and open `navigator/index.html` in a modern browser.

- Search file names, folder paths and keywords.
- Filter by Teams or SharePoint and resource type.
- Import your own local JSON link catalog and export it for your authorized team.
- Open the original Microsoft resource under your existing account permissions.
- Explore a fictional workspace without connecting an account.

The navigator is a new public implementation of the original project's catalog-search concept. It does not automatically crawl Teams or SharePoint, search document contents, authenticate users, or synchronize records. The original organization's full application has not been published because it contains private records and configuration. The earlier [dashboard preview](preview/index.html) remains available separately.

## Planned task and workflow integrations

Waypoint is also intended to let authorized coordinators create and assign Microsoft Planner tasks linked to discovered resources, automate reminders and approvals using Power Automate, and optionally integrate Microsoft Lists, To Do and Power Apps. These live integrations are not yet implemented in the public navigator. See the [task management and Power Automate guide](docs/Task-Management-and-Power-Automate.md).

## Documentation

- [Microsoft 365 navigation guide](docs/Microsoft-365-Navigation.md)
- [Documentation home](docs/Home.md)
- [Security policy](SECURITY.md)
- [Roadmap](ROADMAP.md)
- [Contributing](CONTRIBUTING.md)

Never upload real internal catalogs to this public repository. Microsoft controls resource access; Waypoint is not an authorization system.

## Experimental automatic discovery

The optional [Microsoft Graph discovery utility](discovery/README.md) reads authorized Teams and SharePoint metadata into a local navigator catalog. Its mock-test workflow passed; live tenant sign-in and discovery still require validation. Do not upload private catalogs.

[Wiki publishing instructions](docs/Wiki-Publishing.md) | [Native wiki](https://github.com/test3457890/Waypoint/wiki) | [Releases](https://github.com/test3457890/Waypoint/releases)
