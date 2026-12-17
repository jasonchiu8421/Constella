# 4 · Permissions and privacy

Confirmed 17 December 2026 · Reuses [Management and permission distribution](01-overall-architecture.drawio) and [Inside one personal agent](02-personal-agents-v3.drawio). Update these notes when either boundary changes.

The Directory owns membership. Each service stores its rules and enforces them for direct and delegated requests. Hermes must exclude private conversations, memory and files from organization requests before the first model call and throughout tool use. Privacy and memory-save coverage remain unverified; see [Section 2](02-personal-agents.md).

**Confirmed: 60-second roster checks.** Each consuming service checks the Directory roster version every 60 seconds and fetches the roster if the version changed. A change notice still triggers an immediate fetch without waiting for the next poll.

**Confirmed: suspend access on refresh failure.** If a service cannot verify the roster version or fetch and apply a required update, it suspends membership-dependent access, including in existing sessions, for direct and agent requests alike. Resume checks under current permissions only after confirming the roster is current. A successful unchanged version check suffices if that version is already applied.

**Confirmed: missed removal notices.** End access based on the removed membership at the next check, no later than 60 seconds after removal. A slow or failed refresh cannot extend that deadline. See the [working revision of SR-414 and AS-13](../02-requirements-analysis/mvp-specification.md), pending publication. Separate agent connection revocations still require service confirmation and retries.
