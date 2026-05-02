# Supply Chain Risk Audit

Evaluates dependencies and supply chain security risks. Based on Trail of Bits supply-chain-risk-auditor methodology.

## Trigger
When user asks to audit dependencies, check supply chain risks, or review package security.

## Risk Criteria

Evaluate each dependency against these 6 risk factors:

### 1. Single Maintainer
- Only one person with publish access
- Bus factor = 1
- High risk for account takeover attacks
- Check: `npm info <pkg> maintainers` or GitHub contributors

### 2. Unmaintained Status
- No commits in 12+ months
- Unresolved security issues
- Deprecated by author
- No response to PRs/issues

### 3. Low Popularity
- Very few downloads relative to age
- Few GitHub stars/forks
- No usage by major projects
- Higher risk of typosquatting target

### 4. High-Risk Features
- Native code compilation (C/C++ addons)
- Network access
- File system access beyond package scope
- Post-install scripts (`preinstall`, `postinstall`)
- Dynamic code evaluation

### 5. Known CVEs
- Check npm audit / yarn audit output
- Cross-reference with NVD, Snyk, GitHub Advisory Database
- Evaluate: is the CVE in code paths we use?
- Check if patches are available

### 6. Missing Security Contact
- No SECURITY.md or security policy
- No responsible disclosure process
- No security-related labels or processes

## Workflow

### Step 1: Inventory
```bash
# List all dependencies
cat package.json | jq '.dependencies, .devDependencies'

# Check for known vulnerabilities
yarn audit --json 2>/dev/null || npm audit --json

# Check lock file integrity
ls -la yarn.lock package-lock.json
```

### Step 2: Risk Assessment
For each dependency, score risk (Low/Medium/High/Critical):
- 0-1 risk factors: Low
- 2 risk factors: Medium
- 3-4 risk factors: High
- 5-6 risk factors: Critical

### Step 3: Transitive Dependencies
- Check depth of dependency tree
- Identify dependencies pulling in excessive transitive deps
- Flag any transitive dep with known CVEs

### Step 4: Specific Checks for Token List
- Verify no dependency can modify token list data at build time
- Check that validation logic has no injectable dependencies
- Ensure CI/CD deps are pinned to exact versions
- Verify no post-install scripts modify source files

## Output Format
```
## Supply Chain Audit Results

**Total dependencies**: N direct, M transitive
**Risk Summary**: X critical, Y high, Z medium

### [CRITICAL/HIGH] Package Name (version)
- **Risk Factors**: [list]
- **Used For**: what this dep does in the project
- **Recommendation**: replace/update/pin/remove
- **Alternative**: safer replacement if available
```

## Actionable Remediations
1. Pin all dependencies to exact versions
2. Enable automated security updates (Dependabot/Renovate)
3. Add `npm audit` / `yarn audit` to CI pipeline
4. Review and remove unused dependencies
5. Prefer well-maintained packages from known organizations
