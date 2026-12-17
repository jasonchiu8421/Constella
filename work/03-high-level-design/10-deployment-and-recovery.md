# 3.10 · Deployment and recovery

[Deployment view and recovery table](10-deployment-and-recovery.drawio) · Tab 1 approved 17 December 2026 · Tabs 2–3 pending (recovery table, backup policy) · Last checked 17 December 2026.

## 1 · One organization, three members

This [arc42 deployment view](https://docs.arc42.org/section-7/) maps the software in [Section 1](01-overall-architecture.drawio) to one example deployment. Each solid outer frame is a physical machine. The three people work at the same time, not in alternative versions of the system.

1. **Member devices.** Each runs Hermes Desktop. A calls a local Hermes runtime. B and C reach their own gateways over the network. Closing Desktop alone does not stop a runtime. Existing personal projects stay on the device unless deliberately moved; the private stores shown are runtime data and workspaces, not automatic copies of laptop files.
2. **Shared organization services.** A and B cross the network. C calls the same services across an isolation boundary on the same machine. Each service checks access. Grouped calls do not imply a common proxy. Only the [A2A relay](05-agent-communication.md) delivers colleague requests to the native listeners. See Section 1 for direct file and tracker clients, management, policy distribution and external model calls.
3. **Organization server.** C shares the machine’s availability, not its privileges. Other workloads cannot inspect, alter or control C’s runtime or private state. C can use only authorized resources. Hosted data and existing backups are encrypted. The service agreement must prohibit administrators from inspecting private memory or logs, with possible legal consequences for breach. Before hosting, explain this protection first, then residual technical access, possible model-provider logging and the local option. Isolation technology remains open.

## 2 · Recovery by machine

Each row assumes one machine is off; it does not describe a shutdown notification. The organization relay needs to reach the agent, not track the member’s laptop or Desktop connection. B’s hosted agent can still handle permitted requests. Actions requiring B’s approval cannot proceed without it. Personal work still depends on the selected model, tools and reachable files. A restarting service applies pending membership and revocation changes before serving requests; see [Section 4](04-permissions-and-privacy.md). No automatic failover is assumed. Routine personal backups are outside the MVP.

**Agreed direction, 17 December 2026 — automated encrypted backups and manual disaster recovery.** Back up organization records, settings and hosted personal agents to independent encrypted storage outside the organization server. No standby server. After a restore, apply membership and revocation changes made since the backup before serving requests. Tab 2 states the backup target and manual restore.

## 3 · Backup policy

Tab 3 repeats these tables. Agreed scope and suggested starting settings: exact schedules and commands belong to Stage 8; the backup mechanism is a Stage 4 design.

| Data | Back up |
|---|---|
| Directory, memberships and permissions | Yes |
| Organization files and projects | Yes |
| Tasks, assignments and coordination history | Yes |
| Skill registries and contribution history | Yes |
| Organization agents and their schedules | Yes |
| System configuration and deployment settings | Yes |
| Personal agents hosted by the organization | Yes — agreed 17 December 2026 |
| Members’ independently hosted or local agents | No |

| Setting | Suggested starting point |
|---|---|
| Frequency | Every 6 hours |
| Retention | 7 days of six-hourly backups, 30 daily backups, 12 monthly backups |
| Location | Separate storage outside the organization server, with an off-site copy |
| Protection | Encrypted; one copy protected from deletion by the production server |
| Verification | Automatic integrity checks and quarterly restoration exercises |
| Maximum tolerable data loss | 6 hours |
| Target recovery time | 24 hours |

**Restore after permanent server loss:** prepare a replacement server; install the matching Constella version and dependencies; restore the latest consistent, verified backup; verify memberships, permissions and revocations against changes made since the backup; verify files, tasks, skills and organization agents; reconnect services and agents without duplicate scheduled runs; resume normal operation.

Step four is the critical one: a restore must not reinstate a member removed after the backup was taken.

[Original connection and migration workflow](10-connection-and-migration-reference.drawio) · Former Tab 1, preserved unchanged as unconfirmed input for Stage 4. Detailed design has not started.

Recheck both tabs when placement, isolation or recovery changes. [Specification](../../specs/spec.md): SR-303, SR-312–318, NFR-01–05; AS-8, AS-9, AS-12, AS-18 and AS-31.
