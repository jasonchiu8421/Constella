# Shared file access

[Drawing](06-shared-file-access.drawio) · Stage 3.6 draft, not confirmed or tested. Last checked 2026-12-17. Revise with changes to file routes, custody or authority; retire if superseded.

Hermes Desktop connects to the same runtime regardless of where files live. Private work uses native local access or, conditionally, a selected folder on a separate device. Moving the agent does not move those projects. Organization project tools operate in the authorized team folder, without reverse access to private storage.

1. **M1 · Direct access.** The member’s file tool bypasses Hermes, not the organization’s check. No delegation is needed; the organization must enforce changes even on open direct sessions.
2. **M2 · Personal workspace access.** Replace lookup-only access with authorized edits to the shared original without switching roots. The member or organization admin can restrict this route to reads via CLI, directly or through an agent, not either app. File access must distinguish this route. Hermes refuses restricted personal saves; this cannot prevent manual copying.
3. **M3 · Local access check.** File access pulls the roster immediately on Directory notice and checks its version every 60 seconds, fetching changes. Agent connection revocations are separate. File access owns Stored rules; only authorized management changes them. Direct and delegated operations share one logical decision, not necessarily a separate network call. Admin rank gives no extra file rights. General is for all active members, not unassigned files.

Leo’s open file tool and delegated session both lose team write access on removal but retain an independent read grant until expiry. Organization departure clears individual grants; rejoining restores neither old grant. Attribution remains. Reject revoked agents and apply missed changes before serving after restart. For a missed removal notice, enforce the change by the next check, at most 60 seconds after removal. Suspend membership-dependent access on refresh failure until the roster is current ([Section 4](04-permissions-and-privacy.md)).

Basis: [specification](../../specs/spec.md) SR-122, 317, §3.5; AS-13, 15, 19, 20, 26, 33, 34. [Overview](01-overall-architecture.drawio) and [Personal agents](02-personal-agents-v3.drawio). Adapted `../PM-agent/docs/diagrams/02-file-access-architecture` drawing and notes, decisions 0006, 0009 and 0012. SR-410 replaces the archived lookup restriction; 0009 corrects the old grants arrow and SR-122 narrows General.
