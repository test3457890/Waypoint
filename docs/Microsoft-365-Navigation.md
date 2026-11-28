# Microsoft Teams and SharePoint navigation

## Why Waypoint exists

Teams and SharePoint can distribute documents across channels, document libraries, folders and sites. Waypoint provides a curated search index that helps users find the correct resource and open its original location.

## Configure a catalog

Open navigator/index.html. Export the example catalog, edit its JSON in a text editor, and replace the sample URLs with authorized links copied from Teams or SharePoint. Each entry has title, platform, kind, path, keywords and url. Import the file using the navigator. Supported platform values are Teams and SharePoint; resource types are File, Folder, Channel, Site and List. Commercial SharePoint Online and the documented Teams hostnames are supported in this preview. The file must be at most 2 MB with at most 10,000 entries.

Search metadata and use filters. Click the original resource link. Your normal Microsoft account and resource permissions still apply.

## Privacy

Do not commit internal catalogs to public GitHub. Imported data remains in the tab unless explicitly exported. The navigator does not request credentials, automatically fetch documents or bypass access restrictions. Treat imported catalogs as sensitive and verify destination links.

## Future integration

An opt-in Microsoft Graph connector could enable delegated, permission-aware discovery and search. This is not implemented. It will require tenant consent where applicable, a registered app, appropriate scopes, pagination, error handling and tests using an authorized tenant.

## Original application

The recovered original indexes file paths, tasks, records and guide keywords and opens linked SharePoint resources. It also contains organization-specific operational workflows. The public navigator is a separate implementation, not a complete port of those workflows.
