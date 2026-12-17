# Internal reference · Stage 3.1

[Design review](comparison.html) · [Source](design.md) · [SAD](architecture.md) · [Approved specification](../../specs/spec.md)

## Reuse and corrections

Sources under `../PM-agent/docs/`. Each drawing name covers the `.drawio` and companion `.md` in `diagrams/`. D numbers refer to decisions by prefix. Read against `design/shared-architecture.md:15–33`, `design/system-design.md:121–128,263`, `system-architecture-and-design-options.md:55–66,110–127,155–164` and `notes/development-journey-and-video-log.md:17,31,69–71,122,134,434`. The specification governs conflicts. Existing means inherited target, not verified software.

- `current-architecture` 3,18–44,71 → 1,2,9,10,11. Preserve native profile, separate organization connections, Desktop, remote access and replaceable peer modules. D0001 and D0002 server assumptions yield to in-place joining under D0005. Multi-organization connections enter the MVP. D0003 separates inference from membership. D0014 guides customization. Neither billing nor mobile is a prerequisite.
- `03-directory-architecture` 13–27,43,61–90 and `03-directory-database` 8–20 → 3,4,7,9. D0011 and D0019 separate sign-in, pairing, private records and service-owned rules. Replace two navigation areas with the two approved applications. D0018 supersedes per-service snapshots. D0020 supplies targeted notices and retries, including cleanup after missed departures. Do not infer a Directory project catalogue from the old overview or limit peer roles to the draft person-linked schema.
- `01-a2a-architecture` 12–28,44–50 → 2,4,5,11. Keep relay, receiver and runtime guard. D0004 separates intent from enforcement. D0010, D0013, D0015 and D0016 override the relay’s obsolete “only” label and limit blocks to people. Personal contact outside organization routes confers no shared authority.
- `02-file-access-architecture` 3,10–17,23–39 → 4,6,10. D0006 replaces the old mount. Remote personal-device access stays conditional. D0009 supersedes D0007 and the drawing’s Directory grants arrow. D0012 separates Everyone from General. SR-122 narrows General and SR-410 replaces lookup-only with editing by default.
- `05-task-coordination-architecture` 3,15–36,46–78 → 7. Keep D0002’s member adapter, organization stewardship and independent coordination records. D0008 preserves account attribution but permits assignment loss and direct-share revival. SR-310, SR-705 and SR-708 require different handling. SR-104 and SR-704 displace human-only assignments and universal fields. Native behavior is archive-reported only.
- `04-skill-registry-architecture` 18–22,37–60,76–78,92–115 → 8,11. Keep local preparation, package and metadata separation, live membership and policy ownership (D0010, D0012, D0015, D0017). SR-508 fixes targets per release. A separate request is not a saved publication. No assumption of an independent upstream server.

## Unsettled proposals after reuse checks

No adequate replacement for these particular choices found in the authorized designs. Keys identify feedback, not requirements.

- 2.3 C08: D0004:24 gives the rule but the peer guard misses private saves. Check memory writes; over-filtering could discard useful preferences.
- 4.2 R42: D0018 polling and restart recovery do not establish live freshness. Verify version rather than centralizing permission decisions. Reconcile intervening removals before accepting a newer list. Outages can interrupt access.
- 4.4 C15: D0004 leaves derivation open. Carry restrictions and rebuild from authorized sources. Ambiguity can suppress safe replies.
- 5.4 C14: D0004 allows minor edits but its blanket write lock prevents them. Limit handoff to the specific authorized operation.
- 7.1 R71: the superseded Directory catalogue and tracker-only projects both conflict with current boundaries. Keep the shared project record in coordination. This replaces the earlier C24 proposal.
- 7.3 R73: unmanaged shares can revive on return. Give the integration control over managed changes. Verify inherited, native UI, privileged and last-member paths.
- 7.5 R75: readback cannot reconstruct every transient assignment. Record changes at source or limit editing paths.
- 8.3 C22: release authorship misses non-editors. Associate contributions across versions without assigning rights.
- 8.4 C23: author-controlled copies cannot guarantee current procedures. Reuse the registry under organization stewardship without mandating usage.

## Requirements and scenario coverage

| Design items | Requirements | Scenarios | Distinguishing check |
|---|---|---|---|
| 1.1–1.2 | SR-101 SR-105 NFR-12 NFR-14 | AS-1 | Desktop handoff without private chat |
| 2.1–2.3 | SR-201 SR-202 SR-203 SR-204 SR-205 SR-206 SR-207 SR-208 SR-304 | AS-14 AS-30 AS-22 | Second organization, native learning and personal ownership |
| 3.1–3.2 | SR-301 SR-302 SR-305 SR-307 SR-801 SR-802 NFR-13 | AS-17 AS-29 AS-38 | Invitation effort, separate pairing and denied escalation |
| 3.3, 10.5 | SR-306 SR-312 NFR-02 | AS-7 AS-13 | Replacement survives delayed revocation |
| 4.1–4.3, 7.3 | SR-308 SR-309 SR-310 SR-404 SR-412 SR-414 SR-415 | AS-13 AS-20 AS-26 | Missed removal, open session, independent grant and return |
| 4.4, 5.3 | SR-103 SR-129 SR-130 | AS-2 AS-35 | No indirect disclosure |
| 5.1–5.2, 11.2 | SR-102 SR-121 SR-123 SR-124 SR-127 | AS-16 AS-35 | Verified team context, expiry, deny precedence |
| 5.3–5.4 | SR-106 SR-108 SR-109 SR-110 SR-125 SR-128 | AS-3 AS-16 AS-18 | Owner absent vs offline; routine vs consequential |
| 6.1–6.3 | SR-122 SR-401 SR-402 SR-403 SR-405 SR-407 SR-408 SR-409 SR-410 SR-411 SR-413 | AS-15 AS-19 AS-26 AS-32 AS-33 AS-34 | Direct and delegated access, inheritance, expiry, CLI restriction and copy refusal |
| 7.1–7.3 | SR-104 SR-701 SR-702 SR-704 SR-705 SR-706 SR-707 | AS-6 AS-27 AS-37 | Shared projects, member writes, temporary grants and disable before removal |
| 7.4–7.5 | SR-107 SR-703 SR-708 | AS-21 AS-6 | Responsibility survives assignment loss |
| 8.1–8.2 | SR-501 SR-506 SR-507 SR-508 SR-509 SR-510 SR-511 SR-512 | AS-5 AS-28 AS-36 AS-22 | Defaults, later joiners, release audience, block and retry |
| 8.3–8.4 | SR-406 SR-502 SR-503 SR-504 SR-505 | AS-4 AS-11 AS-22 | Credit non-editors and retain essential templates |
| 9.1–9.2 | SR-601 SR-602 SR-603 SR-604 SR-605 | AS-10 AS-23 AS-9 | Limited role, authorized results and replacement |
| 10.1–10.3 | SR-303 SR-315 SR-316 SR-317 SR-318 NFR-01 | AS-12 AS-18 AS-31 | Choice, contract first, isolation and encryption |
| 10.4 | SR-313 SR-314 NFR-03 | AS-8 | No duplicate runs, renewed credentials and rollback |
| 11.1–11.2 | NFR-08 NFR-09 NFR-10 NFR-11 | AS-25 AS-37 | Upgrade and customization preserve integrity |
| 11.3–11.4 | NFR-04 NFR-05 NFR-06 NFR-07 | AS-9 AS-24 | Independent install and licence audit |

## SAD cross-check

1. Introduction: SAD §1, design 1 and 11.
2. Context: 1–3, 7, 9–11 identify actors, operators, agents, providers and external tools.
3. Strategy: 1.1, 4.1, 11.1 keep rule ownership local to each service.
4. Architecture: 2–9 describe logical responsibilities. Structural drawings await Step 2.
5. Runtime: 1.2, 3.3, 4.2–4.4, 5.4, 7.3–7.5 and 10.4–10.5 cover handoff, refusal and recovery. Integrated review still due.
6. Deployment: 10–11 distinguish personal hosts from organization services.
7. Cross-cutting: 2–6, 8 and 10 address authority, privacy, attribution and recovery.
8. Decisions: pending choices above. Record verdicts in SAD §8.
9. Coverage: matrix above, not runtime evidence. Recheck during Step 4.
10. Risks: unresolved identity proof, first-publication approval, interrupted moves, hosted isolation, independent installation, native tracker enforcement, automatic memory and licence conflict. O-2 leaves compulsory procedures open. O-3 excludes recall of deliberate copies. O-5 and O-10 defer original-chat schedule reports and routine personal backups. O-7/O-8 leave operations and numerical targets open. O-11 needs later verification.
