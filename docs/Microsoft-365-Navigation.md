# Microsoft Teams and SharePoint navigation

Waypoint provides a searchable catalog of resources distributed across Microsoft 365.

## Configure a catalog

Open navigator/index.html. Export the example catalog and replace the sample entries with authorized links copied from Teams or SharePoint. Each entry has title, platform, kind, path, keywords and url. Import the JSON file locally. Supported platform values are Teams and SharePoint; resource types are File, Folder, Channel, Site and List. The preview supports commercial SharePoint Online and documented Teams hostnames, with a limit of 2 MB and 10,000 entries.

Search metadata, apply filters and open the original resource. Existing Microsoft permissions still apply.

## Optional automatic discovery

The experimental [Graph discovery utility](../discovery/README.md) can export metadata from supported Teams and SharePoint resources under delegated Microsoft permissions. Mock tests have passed; live tenant validation remains outstanding. It does not search document bodies.

## Privacy

Keep real catalogs outside public GitHub. Imported data remains in the tab unless explicitly exported. The browser navigator does not request credentials or bypass Microsoft access controls.
