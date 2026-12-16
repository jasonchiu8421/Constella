# Team MVP review · 16 December 2026

[Consolidated specification](mvp-specification.md) · [Acceptance scenarios — checked against revised requirements](mvp-specification.md#5-acceptance-scenarios) · [Open decisions](mvp-specification.md#6-open-decisions)

## Decisions

The review supersedes the [historical comparison](recovered-requirements.md). The specification contains the current wording. Unmarked material remains pending.

| Item | Result | Earlier source |
|---|---|---|
| SR-109 | Accepted | 0004 |
| SR-110 | Accepted | 0004 |
| SR-121 | Accepted with clarification | A2A restrictions, 2026-12-11 |
| SR-122 | Accepted with clarification | 0012 |
| SR-123 | Accepted | 0013, 0015 |
| SR-124 | Accepted with clarification | 0010 |
| SR-125 | Accepted | A2A restrictions |
| SR-126 | Rejected; no separate requirement | §54 |
| SR-127 | Accepted with clarification | 0016 |
| SR-128 | Accepted | 0004 |
| SR-130 | Accepted | 0004 |
| SR-205 | Accepted with clarification | R-22 |
| SR-206 | Accepted | R-22, R-24 |
| SR-207 | Accepted | R-22 |
| SR-208 | Accepted | 0004 |
| SR-311 | Merged into SR-306 | 0020 |
| SR-312 | Accepted with clarification | 0020 |
| SR-313 | Accepted with clarification | §70–75 |
| SR-314 | Accepted | §70–75 |
| SR-318 | Accepted | 0005 |
| SR-316 | Accepted with clarification | 0005 |
| SR-317 | Accepted | 0005 |
| SR-407 | Accepted | R-08 |
| SR-408 | Accepted | Set 1, item 3 |
| SR-409 | Accepted with clarification | 0004, 0009 |
| SR-410 | Accepted | Revised from 0006 · Jason, 2026-12-16 |
| SR-411 | Accepted | V53; 0006 |
| SR-412 | Accepted | 0009 |
| SR-413 | Accepted | 0009 |
| SR-414 | Accepted with clarification | 0018, 0009 |
| SR-415 | Accepted | 0004 |
| SR-507 | Accepted | R-20 |
| SR-508 | Accepted | 0012, 0017 |
| SR-509 | Accepted | §48–50 |
| SR-510 | Accepted | 0015 |
| SR-511 | Accepted | §48–54 |
| SR-701 | Accepted | R-04 |
| SR-702 | Accepted | R-04 |
| SR-704 | Accepted | R-04 |
| SR-705 | Replaced: direct individual and team grants | §56, 60; 0009 |
| SR-706 | Replaced: continuity after departure | §56, 60 |
| SR-707 | Accepted | 0008 |
| SR-801 | Replaced: separate applications | R-23; Jason’s correction, not the historical single application |
| SR-802 | Accepted with clarification | R-23 |
| SR-803 | Merged into NFR-13 | R-23 |
| NFR-02 | Accepted | 0018, 0020 |
| NFR-03 | Accepted | §70–75 |
| NFR-10 | Accepted | Set 1 and 2; R-18 |
| NFR-11 | Accepted | R-01, V35 |
| NFR-12 | Accepted | R-25 |
| NFR-14 | Accepted | R-01 |

## Pending scope notes

These earlier suggestions are not additional approvals. Confirmed pilot requirements take precedence. The choice of web interfaces for the two applications is unconfirmed.

- A phone-friendly remote interface or mobile application. Native coverage should be checked before building one. *(R-07, R-10, R-11)*
- Discord integration. *(R-05)*
- The file curator role, live meeting recording, and a specific chat integration for transcripts. The meeting helper works from an authorized transcript. *(6.4; 6 example)*
- Mirroring, multiple live backends, replication or failover. *(deferred design note)*
- Working on files held on a separate personal device, such as over SSH. This was conditional, not a prerequisite for joining or for the MVP. *(0006)*
- Strong controls against deliberate copying or theft of confidential material. The MVP relies on refusal and guidance, not technical prevention. *(4, MVP note)*
- Ownership of combined skill revisions, compensation, rewards, or rights to reuse shared skills outside the organization. Personal expertise remains protected under SR-204. *(5.5 note)*
- A general multi-tenant account system beyond hosted member isolation. *(PF-003)*
- Task-aware discovery of external skills. *(PF-002)*
- Paid hosting, billing, automatic provisioning of model and service access, and enforced organization budget separation. The MVP may use team-provided access configured by hand; the end-state connection remains the goal. *(R-23; 0003)*
- Whether to require a verified pre-move backup remains undecided. Routine personal backups are outside the MVP (O-10).
- Onboarding people who are new to agents. *(R-25)*
- Other agent runtimes and adapters. *(R-01)*
- Mobile web app, container packaging, one organization per installation, developer workspace tiers, Vikunja as sole authority, and file-to-task automation with Discord updates. These were never approved. *(§142–152)*

## Secondary historical references

| Recovered source | Requirements |
|---|---|
| R-01, R-02, R-25 | SR-101, 301–310; NFR-14 |
| R-04 | SR-701–704 |
| R-06, §70–75 | SR-303, 313, 314; NFR-03 |
| R-08, Set 1 item 3 | SR-407–410 |
| R-18 | NFR-10 |
| R-20 | SR-507–511 |
| R-21 | O-5 |
| R-22, R-24 | SR-201, 205–207 |
| R-23 | SR-801, SR-802, NFR-13 |
| R-25, dashboard use | SR-101; NFR-12 |
| 0003 | Pending scope notes |
| 0004 | SR-109, 110, 128, 130, 208, 409, 415 |
| 0005 | SR-315–318 |
| 0006 | SR-410, 411 |
| 0008 | SR-707, 708 |
| 0009 | SR-402, 409, 412, 413, 705 |
| 0010, 0013 | SR-123, 124 |
| 0012 | SR-122, 508 |
| 0015 | SR-510, 511 |
| 0016 | SR-127 |
| 0017 | SR-508 |
| 0018 | SR-414; NFR-02 |
| 0019 | SR-801, 802 |
| 0020 | SR-306, SR-312; NFR-02 |
