"""Read-only Microsoft 365 discovery for Waypoint. No credentials are persisted."""
import argparse
import json
import os
import sys
import time
import uuid
from collections import deque
from pathlib import Path
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError

BASE = "https://graph.microsoft.com/v1.0/"
SCOPES = ["Team.ReadBasic.All", "Channel.ReadBasic.All", "Sites.Read.All", "Files.Read.All"]

MAX_GRAPH_RESPONSE_BYTES = 8 * 1024 * 1024


def read_graph_json(response):
    raw = response.read(MAX_GRAPH_RESPONSE_BYTES + 1)
    if len(raw) > MAX_GRAPH_RESPONSE_BYTES:
        raise RuntimeError("Graph response exceeds size limit")
    try:
        data = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError):
        raise RuntimeError("Invalid Graph JSON response") from None
    if not isinstance(data, dict):
        raise RuntimeError("Unexpected Graph response shape")
    return data


def write_catalog(path, data):
    # Exclusive creation and restrictive POSIX permissions. Windows inherits ACLs.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as out:
        out.write(data)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def graph_url(url):
    u = urlsplit(url)
    if u.scheme != "https" or u.netloc != "graph.microsoft.com" or not u.path.startswith("/v1.0/"):
        raise ValueError("Untrusted Graph URL")
    return url

def safe_link(url, platform):
    if not isinstance(url, str) or len(url) > 4096:
        return False
    try:
        u = urlsplit(url)
        host = u.hostname or ""
        return (u.scheme == "https" and not u.username and not u.password and not u.port
                and (host.endswith(".sharepoint.com") if platform == "SharePoint"
                     else host in ("teams.microsoft.com", "teams.cloud.microsoft")))
    except ValueError:
        return False

class Graph:
    def __init__(self, token):
        self.token = token
        self.opener = build_opener(NoRedirect())
    def get(self, url):
        url = graph_url(url)
        for attempt in range(4):
            try:
                req = Request(url, headers={"Authorization": "Bearer " + self.token, "Accept": "application/json"})
                with self.opener.open(req, timeout=30) as response:
                    return read_graph_json(response)
            except HTTPError as exc:
                if exc.code not in (429, 503, 504) or attempt == 3:
                    raise RuntimeError("Graph HTTP " + str(exc.code)) from None
                retry = exc.headers.get("Retry-After", "")
                time.sleep(min(60, int(retry)) if retry.isdigit() else 2 ** attempt)
    def collection(self, path):
        url = BASE + path
        seen = set()
        for _ in range(100):
            if url in seen:
                raise RuntimeError("Repeated Graph page")
            seen.add(url)
            page = self.get(url)
            yield from page.get("value", [])
            url = page.get("@odata.nextLink")
            if not url:
                return
        raise RuntimeError("Graph page limit reached")

def discover(graph, site_query, limit=1000, depth=3):
    records, seen, warnings = [], set(), []
    def add(title, platform, kind, path, url):
        if len(records) >= limit or not isinstance(title, str) or not title.strip() or not safe_link(url, platform):
            return
        key = (platform, url)
        if key not in seen:
            seen.add(key)
            records.append({"title":title[:2000], "platform":platform, "kind":kind,
                            "path":path[:2000], "keywords":"", "url":url})
    def collect(path, label):
        try:
            yield from graph.collection(path)
        except RuntimeError as exc:
            warnings.append(label + ": " + str(exc))
    for team in collect("me/joinedTeams", "Teams discovery"):
        if len(records) >= limit:
            break
        name = team.get("displayName") or "Team"
        tid = quote(team["id"], safe="")
        for ch in collect("teams/" + tid + "/channels", "Channel discovery"):
            if len(records) >= limit:
                break
            add(ch.get("displayName"), "Teams", "Channel", name + " / " + (ch.get("displayName") or ""), ch.get("webUrl"))
    if site_query:
        for site in collect("sites?" + urlencode({"search":site_query}), "Site discovery"):
            if len(records) >= limit:
                break
            site_name = site.get("displayName") or site.get("name") or "Site"
            add(site_name, "SharePoint", "Site", site_name, site.get("webUrl"))
            for drive in collect("sites/" + quote(site["id"], safe="") + "/drives", "Library discovery"):
                if len(records) >= limit:
                    break
                name = drive.get("name") or "Documents"
                path = site_name + " / " + name
                add(name, "SharePoint", "Folder", path, drive.get("webUrl"))
                did = quote(drive["id"], safe="")
                queue = deque([("drives/" + did + "/root/children", path, 0)])
                visited = set()
                while queue and len(records) < limit and len(visited) < 1000:
                    endpoint, parent, level = queue.popleft()
                    if endpoint in visited:
                        continue
                    visited.add(endpoint)
                    for item in collect(endpoint, "File discovery"):
                        if len(records) >= limit:
                            break
                        title = item.get("name") or "Untitled"
                        item_path = parent + " / " + title
                        folder = item.get("folder") is not None
                        add(title, "SharePoint", "Folder" if folder else "File", item_path, item.get("webUrl"))
                        if folder and level < depth and len(queue) < 1000:
                            queue.append(("drives/" + did + "/items/" + quote(item["id"], safe="") + "/children", item_path, level + 1))
                if queue:
                    warnings.append("Folder traversal bounded; catalog may be incomplete.")
    if len(records) >= limit:
        warnings.append("Record limit reached; catalog is partial.")
    return records, warnings

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--client-id", required=True, type=uuid.UUID)
    p.add_argument("--tenant-id", required=True, type=uuid.UUID)
    p.add_argument("--site-query", default="", help="SharePoint site search term; omit to discover Teams only")
    p.add_argument("--output", required=True, type=Path, help="Local JSON catalog; do not commit")
    p.add_argument("--limit", type=int, default=1000, choices=range(1, 2001), metavar="1..2000")
    p.add_argument("--depth", type=int, default=3, choices=range(0, 6), metavar="0..5")
    args = p.parse_args()
    if args.output.exists():
        p.error("Output exists; choose a new filename")
    import msal
    app = msal.PublicClientApplication(str(args.client_id), authority="https://login.microsoftonline.com/" + str(args.tenant_id))
    scopes = SCOPES if args.site_query else SCOPES[:2]
    flow = app.initiate_device_flow(scopes=scopes)
    if "user_code" not in flow:
        raise SystemExit("Could not initiate Microsoft sign-in.")
    print(flow["message"], file=sys.stderr)
    result = app.acquire_token_by_device_flow(flow)
    if "access_token" not in result:
        raise SystemExit("Microsoft sign-in did not complete; verify tenant consent and app registration.")
    records, warnings = discover(Graph(result["access_token"]), args.site_query, args.limit, args.depth)
    data = json.dumps(records, ensure_ascii=False, indent=2).encode("utf-8")
    if len(data) > 2 * 1024 * 1024:
        raise SystemExit("Catalog exceeds navigator import limit; rerun with a smaller limit.")
    write_catalog(args.output, data)
    print("Exported", len(records), "resource links. Keep the catalog private.")
    for warning in warnings:
        print("Warning:", warning, file=sys.stderr)

if __name__ == "__main__":
    main()
