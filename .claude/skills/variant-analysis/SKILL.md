# Variant Analysis

Finds similar vulnerabilities across the codebase after an initial bug is identified. Based on Trail of Bits methodology.

## Trigger
When user asks to find similar bugs, variant analysis, or pattern-based vulnerability search.

## Methodology

### Step 1: Understand the Original Issue
- Read the original bug report, CVE, or code change thoroughly
- Identify the root cause (not just the symptom)
- Document the vulnerable pattern as precisely as possible
- Note: what made this specific instance exploitable?

### Step 2: Create an Exact Match Pattern
- Write a search pattern that matches the original vulnerability exactly
- Use `grep -rn` or `ripgrep` to verify it finds the known instance
- If it doesn't match the known bug, refine before proceeding

### Step 3: Identify Abstraction Points
Use the Abstraction Ladder to generalize:

**Level 0 — Exact Match**: The specific variable names, function calls, and values from the original bug.

**Level 1 — Same API, Different Args**: Same function/method called with different but equivalent arguments.

**Level 2 — Same Pattern, Different API**: Same vulnerability class but through a different interface (e.g., different ORM method, different HTTP client).

**Level 3 — Same Root Cause, Different Manifestation**: The underlying mistake appears in a completely different context (e.g., missing validation in a different subsystem).

### Step 4: Iteratively Generalize
For each abstraction level:
1. Write the search pattern
2. Run the search
3. Triage results as: true positive, false positive, or needs investigation
4. Record the false positive rate at each level
5. Stop generalizing when the false positive rate exceeds 80%

### Tool Selection Guide
| Scope | Tool | Best For |
|-------|------|----------|
| Quick text search | `grep -rn` / `rg` | Exact strings, simple patterns |
| Structural patterns | Semgrep | AST-aware, multi-line, typed |
| Data flow analysis | CodeQL | Taint tracking, call graphs |

### Step 5: Analyze and Triage
For each potential variant found:
1. Is the code reachable from an entry point?
2. Is the input attacker-controlled?
3. Are there existing mitigations?
4. What is the blast radius if exploited?

## Output Format
```
## Variant Analysis Results

**Original Bug**: [description]
**Root Cause**: [pattern]
**Variants Found**: N confirmed, M needs investigation

### Confirmed Variant #1
- **File**: path:line
- **Abstraction Level**: N
- **Similarity**: description of how it matches
- **Exploitability**: assessment

### Needs Investigation #1
- **File**: path:line
- **Reason**: why manual review needed
```

## False Positive Management
- Track FP rate per abstraction level
- Document why each FP is not exploitable
- Use FP patterns to refine future searches
