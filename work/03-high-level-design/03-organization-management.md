# Invitations, agent pairing and the Directory · Stage 3.3

[Editable draft](03-organization-management.drawio) · Not confirmed. Last checked 17 December 2026. Revise or retire with the drawing.

This expands the Management API and Directory in [3.1](01-overall-architecture.drawio). Its caller checks apply to every entry point. The two paths are responsibilities within the same API, not separate services.

1. **Invitations.** An authorized admin invites Mina within the admin’s scope. Issuing the invitation does not admit her. On valid acceptance the Directory activates membership, even if her agent is offline. Confirmed 17 December 2026: the Directory stores invitations and updates their status alongside membership. The Management API checks issuance and acceptance.
2. **Agent pairing.** Mina can connect her existing agent in place. Signing in identifies Mina, not the installation. If the intended installation cannot be verified, do not register the link or release credentials; membership stands. The proof and credential exchange is logical, not a choice of protocol or network initiator. Connecting services or models is separate.
3. **Directory.** Keep identity and membership separate from agent links. Replacing a link leaves membership intact. Retry revocation until each affected service confirms the old link is disabled, without affecting its replacement. Leaving ends membership-derived access; returning preserves attribution, not previous grants. Services own enforcement; recording removal is not confirmation.

Sources: [specification](../../specs/spec.md) SR-301–310, SR-312, AS-7, AS-17, AS-20, AS-38; PM-agent Directory architecture and decisions 0019–0020. Invitation delivery, installation proof and credential delivery mechanisms remain open.
