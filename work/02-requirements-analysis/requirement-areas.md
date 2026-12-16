# Requirement areas · Stage 2

2026-12-15. Jason agreed to use these seven areas for review. The status column refers to the proposed requirements, not the grouping. Each area lists what it must cover and the earlier answers recovered for it, so review can start from evidence rather than a fresh interview. Sources are paraphrases of `../PM-agent/specs/requirements.md` and its decisions, plus [parked prior answers](prior-needs.md); they are historical, not re-approved scope.

| # | Area | What it must cover | Recovered evidence | Status |
|---|---|---|---|---|
| 1 | [Collaboration](mvp-specification.md) | Colleagues hand work over through the agents they already use, can tell who acts next, and ask for help without exposing private deliberation. | R-01, R-02, R-25; A2A restrictions (2026-12-11); prior needs: hand-off, responsibility, continuing work. | Reviewed; disclosure details continue in area 4 |
| 2 | Personal ownership | [Reviewed ownership needs](mvp-specification.md) | R-22, R-24; employee-owned learning (R-25); Stage 2 review, 2026-12-15. | Reviewed; shared skills in area 5 |
| 3 | Organization membership | Join from an invitation and connect the existing agent in place; leave without losing the agent; identity and past attribution survive departure; access ends; rejoining keeps the same identity without restoring access. | R-23; Joining and leaving; Decision 0020 (revocation); Jason’s review of 3.1–3.9 below. | Reviewed |
| 4 | Company data protection | Work products and confidential records live in organization storage under scoped grants; departure handling is defined; restrictions follow authorized onward sharing. | R-08; File shares, Decision 0009; tracker departure, Decision 0008; team access and disclosure, Decision 0004. | 4.1–4.9 confirmed; basic IP safeguards only for MVP |
| 5 | Skills and workflow management | Teams have starter skills distinct from voluntary personal sharing. People can install shared skills or consult current procedures on demand, improve skills together and retain contribution history. Sharing does not widen the audience or disclose confidential records. | Skill sharing (2026-12-11); skill audience membership (2026-12-12); Decisions 0012, 0015, 0017; employee-owned learning; starter skills (line 83). | A, B and C confirmed; 5.3 open |
| 6 | Organization agents | Organizations integrate their own replaceable agents. The meeting helper is the MVP example, not a required role. | PM-agent requirements 83–85 and product vision 37–45; Jason’s clarification, 2026-12-15. | Reviewed |
| 7 | Product independence | GPLv3, self-hosting, straightforward setup and safe customization without mandatory hosted services. | R-03, R-09, R-18, R-19; Jason’s decision, 2026-12-16. | Confirmed |

[Confirmed outcomes and examples for areas 3–7](mvp-specification.md)

## Former Set 2 scope

The team starter skills (5.8) and replaceable operational roles (6) are in scope. The earlier phone-friendly remote interface (R-07, R-10, R-11) remains optional outside the MVP per the 1.5 review. Check native coverage before considering a separate client. The historical meeting listener does not require live recording or a specific chat integration for the transcript use case.

## Structural questions for review

- Area 7 describes a property of delivery rather than a need an employee or a team has. Consider a constraint that applies across areas 1–6 instead of a peer area.
- Areas 2 and 4 are opposite sides of one boundary. Splitting them risks one requirement appearing twice with reversed wording; check whether the boundary should be stated once.

## Gaps that need Jason's decision

**Operational skills (5.3).** Can a team require a procedure for specific work? Authorized use is not restricted by workspace (5.7).

## Not a gap

**Information already known or deliberately copied.** Intentional misuse falls under the applicable NDA. Constella does not promise to recall copies or erase knowledge (O-3).

Multi-organization belonging and joining several organizations are stated in the approved brief, so the earlier "deferred" note about multi-team joining is scheduling, not a product decision.
