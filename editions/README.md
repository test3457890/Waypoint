# Waypoint public editions

These editions are derived from existing organizational Waypoint applications, not just the earlier navigator demonstration. They are provided as independent browser-based HTML applications.

| Edition | Reused original functionality | Public adaptation limitations |
| --- | --- | --- |
| [Drone / cyber projects](cyber/index.html) | Original navigation, file catalog search, task assignment guide, onboarding checklists, risk drafting and export, training isolation, three fictional scored exercises | Replaced the embedded project catalog and owner records with examples. Shared workbook and file links are inactive. |
| [Flight simulation](flight-simulation/index.html) | Original flight-project navigation, role and assignment guides, resource search, onboarding checklist, risks and training | Replaced the embedded project catalog and owner records with examples. Shared workbook and file links are inactive. |
| [Organization / club](organization/index.html) | Original recurring-date generator, task status classification and task-export field schema, adapted into an editable local task workspace | Local drafts, recurrence, filtering and configured Power Apps, Lists and Planner link launchers. Direct SharePoint REST persistence and deployed flows have not been ported into this edition. The original inventory, safety and reimbursement workflows are not included. |

## Branding and privacy

The original editions were developed for student organizations and aviation/cyber project teams. The public adaptations intentionally exclude their logos, names of individual members, embedded workspace catalogs, private SharePoint links, tenant/app identifiers and operational records. No organizational logo files are included. Public examples are fictional. The original organizational installations remain separate and unchanged.

The public versions do not imply endorsement by those organizations or Microsoft.

## Run

Download or clone the repository and open the relevant index.html in a modern browser. Use the separate [Microsoft resource navigator](../navigator/index.html) to configure real links. The optional [Graph discovery tool](../discovery/README.md) can prepare a local catalog, subject to authorization and live tenant validation.

Never commit a real internal catalog, task export or organization logo to the public repository. Live task assignments must be saved in the authoritative Microsoft service and confirmed there. A local draft or successful browser test is not proof of a live task submission.
