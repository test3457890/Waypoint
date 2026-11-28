# Native wiki publishing

The source files in wiki/ are ready for publication. They are repository files, not native GitHub Wiki pages.

A repository maintainer must enable Wikis if necessary, open https://github.com/test3457890/Waypoint/wiki, and create the first Home page through GitHub. For the initial page, paste wiki/Home.md.

After initialization, a maintainer with authenticated Git access may clone https://github.com/test3457890/Waypoint.wiki.git, copy the reviewed wiki Markdown files into that separate repository, commit and push. Do not overwrite existing wiki pages without reviewing their contents. Restrict wiki editing to collaborators in repository settings. Do not commit access tokens or internal links.

The connected repository API does not provide a native wiki write operation. Publication is not verified until the native wiki is inspected.
