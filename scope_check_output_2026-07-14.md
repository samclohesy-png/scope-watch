# Scope Check — Project Atlas
Transcript: transcript_2026-07-14.txt
BRD baseline: project_atlas_brd.md (v1.2)

## Flags raised: 3

---

### 🔴 HIGH — New requirement raised, out of current scope
**BRD says (Section 3, Out of Scope):** SSO / enterprise identity federation explicitly excluded.
**Transcript said:** Client IT Lead raised SSO via Azure AD for the enterprise accounts team,
suggested folding it into the existing login build. Delivery Lead flagged it as new scope
requiring proper scoping, not a bolt-on. Client IT Lead confirmed enterprise team will likely
chase this directly.
**Why it matters:** Directly contradicts an explicit exclusion. Was verbally acknowledged as
"new requirement" in the room but no Change Order was raised or referenced. Risk of this
becoming an assumed inclusion if not formally logged.
**Suggested action:** Confirm Change Order process was actioned; if not, log this before the
enterprise team raises it as an expectation.

---

### 🟠 MEDIUM — Timeline risk to a fixed, chargeable window
**BRD says (Section 5 & 6):** UAT is a fixed 2-week window, client resourcing confirmed;
delays caused by client-side availability are chargeable.
**Transcript said:** Client PM said their test lead has two people out on leave during the
UAT window and they may need to push UAT back by "a couple of weeks." Delivery Lead flagged
this triggers a change conversation per the SoW, client agreed to discuss separately.
**Why it matters:** This is a live commercial exposure — the BRD's own terms make this
chargeable, and it was raised but not yet formally resolved.
**Suggested action:** Get this on the change log now, before it's forgotten as "an aside."

---

### 🟡 LOW — Scope boundary reaffirmed, no action needed
**BRD says (Section 3):** English only for v1, multi-language explicitly out of scope.
**Transcript said:** Client asked about French for a Canada rollout; Tech Lead confirmed
out of scope per BRD, client accepted this.
**Why it matters:** Not a drift — scope boundary held and was correctly reinforced in the
room. Logged for visibility only, no action required.
**Suggested action:** None. Included so the record shows the boundary was tested and held.

---

## Not flagged (checked, no drift)
- Bidirectional Zendesk sync confirmed working — matches R5, no discrepancy.
- Dashboard, order history, password reset — status update only, no scope implication.
