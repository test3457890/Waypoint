# Waypoint: deferred development plan

Status: proposed backlog only. This is a documentation handoff, not an instruction to start implementation or a claim of availability. Begin only when a maintainer selects this work. Existing repository instructions and accepted work take precedence.

## Objective
Improve organizational resource discovery and continuity through a permission-preserving navigation layer.

## Suggested sequence
1. Review current mock validation and Microsoft Graph optional discovery limitations.
2. Add a synthetic resource ownership and handoff catalog with documented owner role, last review date and links to existing services.
3. Provide an accessible export/import and review workflow for stale resources, without copying document contents or bypassing permissions.

## Acceptance and boundaries
Use delegated least privilege and explicit consent for future integration; test denied permissions and redacted fixtures. No live tenant work without authorization.

## Contributor handoff
- Re-read the current README, agent instructions, roadmap and open pull requests. Check scope and permissions before reusing any material.
- Propose a small, reviewable implementation with explicit acceptance criteria; record source, tests, limitations and remaining tasks.
- Use synthetic or separately authorized data only. No new external integration, deployment, release, or product claim without separate maintainer review.
