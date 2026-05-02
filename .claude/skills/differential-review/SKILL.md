# Differential Security Review

Multi-phase security-focused code review framework. Based on Trail of Bits differential review methodology.

## Trigger
When user asks to review a PR, diff, or set of changes for security implications.

## Phase 1: Intake & Triage
1. Identify all changed files and their categories:
   - **Hot**: auth, crypto, payments, access control, input parsing
   - **Warm**: business logic, data transforms, API handlers
   - **Cold**: docs, tests, styling, formatting
2. Estimate review depth needed based on risk
3. Check for red flags: large diffs, unusual file types, binary changes

## Phase 2: Structural Analysis
1. Map the call graph of changed functions
2. Identify entry points (public APIs, event handlers, CLI args)
3. Trace data flow from entry to exit
4. Note trust boundaries crossed

## Phase 3: Adversarial Analysis
Model the attacker at each entry point:

### Define the Attacker
- What access level? (anonymous, authenticated, admin, internal)
- What can they control? (HTTP params, headers, body, file uploads)
- What is their goal? (data theft, privilege escalation, DoS, RCE)

### Identify Attack Vectors
For each entry point, enumerate:
- Can untrusted input reach sensitive operations?
- Are there type confusion opportunities?
- Can race conditions be triggered?
- Are there TOCTOU (time-of-check-time-of-use) windows?

### Rate Exploitability
- **Trivial**: No special knowledge or tools needed
- **Moderate**: Requires understanding of the system
- **Difficult**: Requires chaining multiple issues
- **Theoretical**: No practical exploit path identified

## Phase 4: Pattern Matching
Check changed code against known vulnerability patterns:

### Security Regressions
- Was a security check removed or weakened?
- Was a validated path replaced with an unvalidated one?
- Were security headers or CSP rules loosened?

### Missing Validation
- New input fields without validation
- New API endpoints without auth
- New file operations without path sanitization

### Access Control
- Changed permissions or role checks
- New admin-only features without proper guards
- Removed or bypassed authorization checks

### Data Handling
- New logging that might capture sensitive data
- Changed serialization that might expose internals
- New external API calls leaking internal data

## Phase 5: Report

### Escalation Triggers (stop review, flag immediately)
- Hardcoded credentials or API keys
- Disabled security controls
- Known-vulnerable dependency added
- Arbitrary code execution path
- Authentication bypass

### Finding Format
```
### [SEVERITY] Finding Title
**Location**: file:line
**Category**: OWASP category or CWE
**Description**: What the issue is
**Attack Scenario**: How it could be exploited
**Recommendation**: Specific fix with code example
```

### Summary Table
| # | Severity | File | Finding | Status |
|---|----------|------|---------|--------|
| 1 | Critical | ... | ... | Open |

## Rationalizations to Reject
- "It's just a refactor" — refactors can introduce subtle logic changes
- "Tests pass" — tests verify intended behavior, not adversarial behavior
- "It worked before" — the context may have changed
