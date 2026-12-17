# 3.8 · Skill registries

[Confirmed drawing · v3](08-skill-registry-v3.drawio) · Closed and last checked 17 December 2026. Update or retire these notes with the drawing.

## 3.8.1 · Overall skill architecture

One Hermes Agent loop uses the Tool dispatcher for both registries. The white boxes group functions, not separate services. Each function calls its own registry’s Local access check. The registries can share infrastructure. Neither grants access to underlying source records.

The [overview’s permission pattern](01-overall-architecture.drawio) applies independently to each registry. The Management API routes membership and pairing to Directory and rule changes to the relevant Management interface. That interface writes Stored rules; the Local access check reads them. Directory notifies each registry, which fetches the roster immediately and checks its version every 60 seconds. Suspend dependent access on refresh failure, acknowledge agent revocations separately and apply pending changes before serving after restart.

## 3.8.2 · Collective Wisdom Registry

The publication function reads Local skill storage. Review a generalized package without private details before publishing. Discovery reads authorized metadata only. Installation downloads a chosen release into the same native library. The loop loads it directly on later uses. Starter skills and updates are optional.

Check publishing authority and audience separately. Default to the configured audience (initially Everyone); limit by scope, not count. Team exceptions apply only in the verified context. On failure save no release. For excess scope alone, request separate approval and retry. Approval cannot override an individual publishing block, which does not prevent authorized reads. Store chosen targets per release, not the roster or context. Later members of a targeted team qualify.

Prefer proposing improvements to the original. Only the skill owner can accept or reject a proposal. Pending and rejected proposals leave the original unchanged. Acceptance does not bypass publication checks. Publishing a separate derivative is a fork, allowed by default unless the original owner disables it. Ordinary publishing and audience rules still apply. Private edits are not forks.

## 3.8.3 · Organization Skill Registry

The organization owns procedures from creation. Members create them directly in the registry, never by converting personal skills or importing Collective Wisdom releases. By default any active member can create, publish, edit and use them without a PR or approval. Organizations can code narrower restrictions at the Local access check. Saves take effect immediately. Hermes fetches the current procedure and template on each use and performs the work without installation. This requires connectivity but keeps the procedure available after its author leaves.

## Verification for later stages

Both registries must retain named contributions across revisions and departures, including reports without edits. Attribution alone does not determine rights. Verify non-editing reports for Collective Wisdom (submission is not drawn separately), the 60-second removal bound and restart behaviour. Mandatory procedure use remains open (O-2).

[Specification](../../specs/spec.md): SR-203–204, 308–309, 405–406, 414, 501–512; AS-4, 5, 11, 13, 22, 28, 36.
