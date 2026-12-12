# Prior user needs · historical evidence only

Parked until Stage 2. Do not use this in Stage 1. Read after independently outlining requirements from the approved product definition. These are paraphrases from earlier product conversations, not a complete inventory or approved scope. References identify earlier requirement rows for traceability only. Do not carry their numbers, proposed solutions or delivery order into the new baseline by default.

| Earlier user goal | Historical reference |
|---|---|
| Help people coordinate work through agents they already use. Start with project work without imposing one workflow. | R-01, R-02, R-25 |
| Retain personal memory, learning and conversations across workplaces. Joining or leaving should not reset an agent or give colleagues access to private history. | R-22, R-24, R-25 |
| Join and leave easily. People should know who can act on their behalf and be able to withdraw that authority without losing their identity or past attribution. | R-23, R-25 and joining/leaving discussion |
| Hand work to colleagues, know who is responsible and preserve enough shared information to continue work when a tool changes. | R-04, R-25 |
| Use shared files within granted access. Asking a colleague for help should not expose confidential information. | R-08, R-24 and disclosure discussion |
| Choose what expertise to share, who receives it and what to adopt. Reusable learning and confidential company records are different. | R-20, R-25 |
| Choose where to work, access work remotely or by phone and receive useful progress updates in the conversation where work began. | R-06, R-07, R-10, R-11, R-21 |
| Let other organizations run, adapt and extend the product independently. Earlier interest in specific integrations is not a new dependency. | R-03, R-05, R-09, R-17, R-18, R-19 |

## Answers to recover without repeating the interview

These are historical candidates, not new approvals. Source labels below are searchable in `../PM-agent/specs/requirements.md` from the Constella root. Check the [lookup rules](../plans/development.md#archive-boundary) before asking about a gap.

| Topic | Previously stated outcome | Source label |
|---|---|---|
| Joining | Connect in place. Moving the agent to another host is optional, not a condition of joining. | Joining and leaving; Step 2 hosting choice |
| Replacing an agent | A member can withdraw the old agent’s access without leaving the organization or disabling its replacement. | A2A restrictions; `../PM-agent/docs/decisions/0020-agent-connection-revocation.md` |
| Returning after departure | Keep the same identity and past attribution, but do not restore old managed access. Leaving one team alone does not cancel an independent personal file share. | Joining and leaving; File shares |
| Day-to-day work | People use existing tools for daily work and visit management controls only when needed. | Dashboard use |
| Sharing expertise | Sharing is deliberate. An omitted audience uses the configured default without another question. Later team members can see skills shared with that team. | Skill sharing; Skill audience membership |
| Privacy | Employees keep reusable learning. Private work must not be turned into a company-owned copy of their expertise. | Employee-owned learning |

Source: pre-reset PM-agent product vision, user discussions and historical requirements register, 2026-12-12. These notes deliberately omit the old system breakdown. Check scope, privacy, portability and explicit commercial or licensing constraints separately; absence here does not mean a requirement was rejected.
