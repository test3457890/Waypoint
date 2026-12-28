# Waypoint

A smarter file and resource manager for Microsoft Teams and SharePoint.

Waypoint helps people find files, folders, channels, sites, lists and organizational resources across Microsoft 365 without navigating complicated workspace structures. It provides a searchable navigation layer over existing Microsoft services rather than replacing them.

<!-- waypoint-gallery-start -->
## Screenshots

Actual browser captures of the public navigator v0.2.0, using a fictional workspace. No private organizational records or logos are shown.

### Resource navigator

![Waypoint resource navigator in light mode](screenshots/navigator.png)

| Dark mode | Mobile layout |
| --- | --- |
| ![Dark mode navigator](screenshots/navigator-dark.png) | ![Mobile navigator](screenshots/navigator-mobile.png) |

[Browse all screenshots](screenshots)
<!-- waypoint-gallery-end -->

## Get started

[Download the repository](https://github.com/test3457890/Waypoint/archive/refs/heads/main.zip), extract it, open `Start-Here.html` and press **Open Waypoint**. You can also open `navigator/index.html` directly.

- Search resource titles, folder paths and keywords.
- Filter by Microsoft service and resource type.
- Import and export local resource catalogs.
- Open original resources using existing Microsoft permissions.
- Try the fictional demonstration workspace without connecting an account.

The navigator searches catalog metadata, not document contents. Optional [Microsoft Graph discovery](discovery/README.md) can generate a local catalog using delegated permissions. Mock tests passed; live tenant validation remains outstanding.

## Task and workflow tools

The [task workspace](editions/organization/index.html) supports local task drafts, recurring dates, status filtering, export and configurable links to Power Apps, SharePoint Lists and Planner. Direct task submission and deployed Power Automate flows are not bundled with this public build. See the [integration guide](docs/Task-Management-and-Power-Automate.md).

Additional [optional workspace examples](editions/README.md) demonstrate navigation, onboarding, risk tracking and training using fictional data.

## Privacy

Waypoint distributes software, not organizational content. Real documents, member records, task assignments, private links, credentials, tenant configuration and third-party logos must remain outside this public repository. Microsoft permissions remain authoritative. Public examples use fictional data.

## Documentation

- [Getting started](docs/Getting-Started.md)
- [User guide](docs/User-Guide.md)
- [Microsoft 365 navigation](docs/Microsoft-365-Navigation.md)
- [Architecture](docs/Architecture.md)
- [Security](SECURITY.md)
- [Roadmap](ROADMAP.md)
- [Contributing](CONTRIBUTING.md)
- [Releases](https://github.com/test3457890/Waypoint/releases)
- [Wiki publishing instructions](docs/Wiki-Publishing.md)

The navigator prerelease and optional workspace examples have different verification scopes. See the relevant GitHub Actions results before deploying.
