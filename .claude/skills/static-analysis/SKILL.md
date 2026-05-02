# Static Analysis

Automated security scanning using Semgrep and CodeQL. Based on Trail of Bits static-analysis methodology.

## Trigger
When user asks to run static analysis, automated scanning, or SAST tools.

## Semgrep Workflow

### Step 1: Determine Available Rulesets
```bash
# Check if semgrep is available
which semgrep 2>/dev/null

# If not available, use pattern-based grep as fallback
```

### Step 2: Run Analysis
When Semgrep is available:
```bash
# Run with security rulesets, metrics disabled
semgrep --config=auto --metrics=off --json .

# Run specific security rules
semgrep --config=p/security-audit --metrics=off .
semgrep --config=p/owasp-top-ten --metrics=off .

# Third-party rulesets (Trail of Bits, 0xdea)
semgrep --config=p/trailofbits --metrics=off .
```

### Step 3: Manual Pattern Scanning (Fallback)
When automated tools aren't available, search for common vulnerability patterns:

```bash
# Hardcoded secrets
grep -rn "api[_-]key\|secret\|password\|token" --include="*.ts" --include="*.js" --include="*.json" .

# Dangerous functions
grep -rn "eval\|exec\|Function(\|child_process\|execSync" --include="*.ts" --include="*.js" .

# SQL injection patterns
grep -rn "query.*\+.*\|query.*\$\{" --include="*.ts" --include="*.js" .

# Insecure HTTP
grep -rn "http://" --include="*.ts" --include="*.js" --include="*.json" .

# Debug/test code left in production
grep -rn "console\.log\|debugger\|TODO.*hack\|FIXME.*security" --include="*.ts" --include="*.js" .

# Unsafe deserialization
grep -rn "JSON\.parse\|deserialize\|unserialize\|pickle\|yaml\.load" --include="*.ts" --include="*.js" .

# Path traversal
grep -rn "\.\./\|path\.join.*req\|readFile.*req\|readFileSync.*input" --include="*.ts" --include="*.js" .

# Weak crypto
grep -rn "md5\|sha1\|Math\.random\|crypto\.createHash.*md5" --include="*.ts" --include="*.js" .
```

### Step 4: Token List Specific Checks
```bash
# Validate all token addresses are proper format
grep -rn "address" src/ --include="*.json" --include="*.ts"

# Check for duplicate entries
# Check for suspicious logo URLs
grep -rn "logoURI\|logo" src/ --include="*.json" | grep -v "https://"

# Validate chain IDs
grep -rn "chainId" src/ --include="*.json" --include="*.ts"
```

## SARIF Output Processing
If tools produce SARIF output:
1. Parse results grouped by severity
2. Deduplicate findings across tools
3. Filter out known false positives
4. Cross-reference with project-specific suppressions

## Output Format
```
## Static Analysis Results

**Tool**: Semgrep / Manual grep patterns
**Rules**: ruleset used
**Files Scanned**: N

### Findings by Severity
| Severity | Count |
|----------|-------|
| Error    | X     |
| Warning  | Y     |
| Info     | Z     |

### [SEVERITY] Rule ID — Description
- **File**: path:line
- **Code**: snippet
- **Fix**: recommendation
```
