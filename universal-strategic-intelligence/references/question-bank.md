# Question bank (take only one per round)

Format: one sentence on "what this answer will change", then 2–4 mutually exclusive options, the last being "Not sure — need to check first".

## A. How decisions get made
- Who signs off on this solution? (Me / my team / cross-team review / not sure)
- When trade-offs bite, which dimension wins? (Speed to launch / long-term maintainability / compliance and auditability / cost)
- Which constraints are non-negotiable? (Permissions / data consistency / no changes to standard / time window)
- When rules conflict, whose rule governs?

## B. Where information comes from
- What is the factual basis? (Live system test / official docs / team experience / nothing yet)
- What information does only one person or system hold? Can we get it?
- What means does the current environment allow? (Configuration / extension / custom development / request-only)
- Has anything been tried before, and why did it fail?

## C. How results get checked
- What evidence would convince you it is correct? (Logs / table records / screenshots / automated tests)
- Who verifies, and in which environment?
- What failure consequences are acceptable?
- What records must be kept for later traceability?

## D. Scope and boundaries (when needed)
- What exactly may change, and what must never change?
- Who may do it, and within what scope?
- After this is done, what downstream behavior must stay unchanged?
