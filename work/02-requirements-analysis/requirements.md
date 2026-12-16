# Product requirements

Historical review notes only. Use [the working draft](mvp-specification.md) for current requirements.

## Personal ownership

Area 2 · Reviewed 2026-12-15. Joining or leaving an organization does not reset or split a person's agent identity or memory. Personal documents, memory and conversations (including work chats) stay private. People retain personally developed skills and choose what expertise to share.

Basis: Stage 2 review; historical references R-22, R-24 and R-25.

## Area 3 · Organization membership

Confirmed 2026-12-15. Constella assumes people keep using one familiar personal agent. Moving that agent to another computer is different from replacing it.

- **3.1** People can join through an authorized invitation with minimal setup.
- **3.2** Members can connect their existing agent where it runs without exposing private information. Each member decides whether to keep the agent on their own computer or move it to an always-on server for more reliable communication. Neither moving nor continuous availability is a condition of membership.
- **3.3** People can belong to several organizations and teams at once.
- **3.4** Members can easily connect to authorized organization services and AI models independently of joining or moving the agent.
- **3.5** Members can disconnect or replace an agent without changing membership. Replacement is an exception, not the recommended path: memory and personal skills may be difficult to transfer between agents.
- **3.6** Administrators can manage teams, members, permissions and removals.
- **3.7** Leaving a team or organization ends access granted by that membership.
- **3.8** Past decisions, contributions and task ownership remain attributed to the person.
- **3.9** Returning members keep their identity but do not automatically regain previous permissions.

Examples: Mina’s agent can answer Leo while she is away if her laptop is online. If she shuts it down, the agent may be unreachable; Mina remains a member. If she leaves and later rejoins, her name still appears on an earlier decision, but access to a restricted file must be denied unless newly authorized.

## Area 4 · Company data and capabilities

Confirmed 2026-12-15, grouped by outcome:

- **Custody (4.1):** Keep work products and confidential records in organization-controlled storage.
- **Access (4.2–4.4, 4.8):** Grant access to teams or individuals, including temporarily. Agents cannot exceed their owners’ permissions. Contact grants no record access. Departure ends access, including existing sessions.
- **Disclosure (4.5–4.7):** Restrictions follow information through summaries, onward sharing and work across organizations. An agent must not reveal a restricted figure indirectly.

**Team MVP (Jason, 2026-12-15):** Permission to use sensitive information does not authorize personal copies. An agent may review a restricted estimate for an authorized member but must refuse to save it to their personal computer. A skill can guide the agent; it cannot prevent manual copying. Stronger controls against deliberate theft are deferred.

**Business continuity (4.9, Jason, 2026-12-15):** When someone leaves, authorized colleagues must still be able to run the organization’s workflows using the essential skills and templates developed for them, including templates embedded in skills. This does not require access to the former member’s private agent or personal skill library.

Example: The estimator leaves unexpectedly. A colleague can prepare the next estimate with the team’s review skill and its built-in template. Keeping only past estimates would fail this test.

## Area 5 · Skills and workflow management

Confirmed by Jason on 2026-12-15:

- **5.1 (A)** Individuals choose whether to publish shared personal skills or install a copy in their own agent.
- **5.2 (B)** The organization maintains operational skills centrally. An authorized personal agent can retrieve the current procedure on demand and perform the work without installing a personal copy.
- **5.4** Multiple people can improve shared and operational skills together.
- **5.5** Preserve contribution and revision history.
- **5.6** Operational skills remain available to authorized colleagues after their creators leave (4.9).
- **5.8** Teams can start with a common set of skills without anyone having to publish personal skills. This does not make every starter skill mandatory.

For 5.5, preserve who contributed what as a shared skill evolves, including work that did not involve editing it. Leave room for the community to define additional kinds of contribution. Attribution alone does not determine ownership, rewards or rights after departure. Those policies are deferred.

Example: Alice shares a method, Bob identifies a flaw and Charlie fixes it. After another revision, authorized colleagues can still distinguish all three contributions. Showing only the latest editor would fail this example.

## Area 6 · Organization agents

- **6.1** An organization can assign an agent ongoing responsibilities and limit its permissions to the shared resources needed for those duties. The role does not depend on an employee’s personal agent staying online.
- **6.2 (C)** Personal agents can request work from an organization agent and receive authorized results. Requests do not bypass permissions or required human approvals.
- **6.5** Organizations can connect, customize and replace their own agent modules without changing how colleagues and their personal agents collaborate. Constella does not prescribe the roles.

**MVP example: meeting helper.** Mina’s personal agent asks the helper to summarize an authorized transcript. It returns decisions and follow-up items, distinguishes proposals from decisions and refuses to disclose restricted details to an unauthorized colleague. Replacing the helper must not require employees to change personal agents. This demonstrates the integration; other organizations need not use a meeting helper.

Scope clarification, 2026-12-15: former 6.3 is the example above, not a universal requirement. Former 6.4 (file curator) is not required for the MVP. Source for 5.8 and 6: Jason’s review and `../PM-agent/docs/product-vision-and-milestone-boundaries.md:37–45`, `../PM-agent/specs/requirements.md:83–85`.

## Area 7 · Product independence

Confirmed by Jason, 2026-12-15:

- **7.1** Release Constella’s own code as open source under MIT.
- **7.2** Organizations can run all Constella services and keep their data on infrastructure they control.
- **7.3** Neither our hosting, Nous-hosted team services nor proprietary SaaS is required. Prefer permissive licences; exclude AGPL and restrictive service licences from mandatory dependencies.
- **7.4** Teams can add or replace tools, skills and integrations without substantial changes to the core.
- **7.5** Other organizations can install and configure Constella using straightforward instructions.
- **7.6** Teams can customize Constella with AI coding assistants while preserving privacy, access controls and data integrity.

Example: Another team follows the setup instructions, runs Constella on its own server and connects its own module instead of the meeting helper. Requiring a hosted team account or weakening access controls to do so fails this test.
