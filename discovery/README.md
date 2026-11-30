# Microsoft 365 discovery (experimental)

This optional local Python utility uses delegated Microsoft Graph permissions to discover Teams channels and SharePoint sites, document libraries, files and folders, then exports a JSON catalog compatible with Waypoint. It reads metadata only. It does not read document bodies, write tasks, sync automatically in the background, or enumerate all possible shared channels and resources.

## Setup

Use Python 3.10 or newer. In a virtual environment, install MSAL with `python -m pip install msal`. Use an authorized single-tenant Microsoft Entra application registration with public client flows enabled and delegated permissions Team.ReadBasic.All and Channel.ReadBasic.All. For SharePoint search and file discovery, also grant Sites.Read.All and Files.Read.All. Tenant administrators may need to consent. These read permissions are broad; omit SharePoint discovery if unnecessary and follow organizational policy.

Run from the repository root:

```
python discovery/graph_discovery.py --client-id YOUR-APP-UUID --tenant-id YOUR-TENANT-UUID --site-query "Your site name" --output private-catalog.json
```

Omit --site-query for Teams only. Sign in directly at the Microsoft verification site shown by MSAL; never share the device code or credentials with anyone. Use --limit and --depth to bound discovery. Import the exported catalog into navigator/index.html. Never commit the catalog to GitHub. Keep it in an approved local location; it contains internal metadata and links.

Tokens are held in memory and no persistent token cache is created by the utility. Graph JSON responses are capped at 8 MiB per page. New catalog files use exclusive creation and restrictive POSIX permissions; on Windows they inherit directory ACLs, so choose an access-controlled directory. Existing Microsoft permissions remain authoritative. Commercial Microsoft 365 only. Shared-channel coverage and depth are limited. The tool reports HTTP failures and can return partial results.

Run mock tests: `python -m unittest discover -s discovery -p "test_*.py"`. Live tenant authorization and integration testing remain required. This is an experimental implementation, not a verified live connector.

References: https://learn.microsoft.com/en-us/graph/api/user-list-joinedteams?view=graph-rest-1.0 and https://learn.microsoft.com/en-us/graph/api/drive-list?view=graph-rest-1.0
