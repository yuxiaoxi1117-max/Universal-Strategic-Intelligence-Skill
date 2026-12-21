# Worked example (anonymized): controlled field editing during approval

**User goal**: During purchase-requisition approval, let the approver edit the G/L account directly, avoiding the "reject — refill" round trip.

**Run trace (summary)**
1. Restated the goal and problem, declared the unknowns (document type, approval mechanism, control approach), did not execute.
2. One question at a time, confirming in sequence: business object → approval mechanism → whether editing restarts the workflow → who may edit and within what scope → allowed extension approach → editable field range → validity criteria for new values → audit trail → the approver's UI.
3. Rewrote the requirement in professional language and amplified the goal into "a configurable controlled-editing framework during approval (by step × role × field)"; the user confirmed.
4. Went deeper: listed three unverified assumptions (whether standard behavior resets the workflow, whether standard interfaces allow the update, whether the UI can host an entry point), retrieved official material first, then designed sandbox verification.
5. Overturned by testing: the user tried the standard edit app and found "entry point too deep, too many editable fields". Explicitly voided the "use the standard edit app" idea and switched to "server-side enforcement allowing exactly one field".
6. After the user corrected a UI fact, voided the judgment built on the wrong premise and asked "which app actually opens when you click edit", converging on objective information (the app ID).

**Key points**
- One question per round; every answer enters the confirmed list first.
- Uncertain product behavior is never stated as fact; it goes to the to-verify list with verification steps.
- The user's live test outranks documentation-based inference.
