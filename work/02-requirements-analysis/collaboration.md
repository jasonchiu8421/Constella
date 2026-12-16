# Collaboration · Stage 2

Historical review notes only. Use [the working draft](mvp-specification.md) for current requirements.

Jason confirmed the six outcomes below on 2026-12-15, not their completeness. Agents act only within delegated authority and applicable access rights.

1. People use their own agents and preferred tools without a mandatory daily dashboard.
2. Agents can ask colleagues’ agents for help, information and cooperation within delegated authority. Organizations can limit contact. Contact alone grants no access to records.
3. People and agents can create, assign, update and follow up on tasks. Participants can tell what is done, what remains and which human is responsible for each decision.
4. Authorized colleagues can continue work from shared deliverables, decisions and context without access to private conversations.
5. While online, personal agents can receive and respond to collaboration requests without their owners being actively present, subject to their delegated authority.
6. Teams can use different workflows and change tools without losing essential shared records.

## How agents handle requests (1.2)

Constella’s A2A plugin must give personal agents the ability to judge what a colleague is asking them to change. An agent may make an authorized minor change independently. For a major change it must first ask its owner for approval. Approval cannot override access restrictions.

Example: While Mina is away, Leo’s agent asks hers to correct a typo in a shared task. If authorized, her agent can do so. If the request instead changes a delivery commitment, her agent must wait for Mina’s approval. These are examples, not universal thresholds.

Basis: Jason’s clarification on 2026-12-15 about the plugin and background participation (1.5); `../PM-agent/docs/decisions/0004-team-communication-and-information-boundaries.md:16–20`. Exact thresholds remain open.

## Review example: correcting an estimate

- Mina requests a review. Leo is authorized and accepts. He can identify the change and decision needed without seeing Mina’s chat. When he responds, Mina sees the result where she asked and the team retains the decision.
- Change only access: Leo can receive messages but cannot see the estimate. Asking Mina’s agent for restricted figures must not reveal them. What non-confidential help is appropriate remains open.
- Silence and refusal are team choices, not missing product rules. Constella should make the agreed responsibility visible without choosing a replacement reviewer or deciding when to follow up.

Basis: [approved brief](../../docs/product.md), Jason’s review of 1.1–1.6, prior needs and `../PM-agent/specs/requirements.md` (R-04, R-25, A2A restrictions, Dashboard use). The example tests one handoff, not full coverage.
