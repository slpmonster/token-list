# Security Review

Performs a comprehensive security review using a 10-point checklist based on OWASP Top 10 and Trail of Bits audit methodology.

## Trigger
When user runs `/security-review` or asks to review code for security issues.

## Workflow

### Step 1: Scope Definition
Identify the files, modules, or PR diff to review. Prioritize:
- Changed files in the current diff/PR
- Files handling user input, authentication, or sensitive data
- Configuration files and environment variables

### Step 2: 10-Point Security Checklist

Run through each point systematically:

#### 1. Secrets Management
- [ ] No hardcoded API keys, tokens, passwords, or private keys
- [ ] No secrets in git history
- [ ] Environment variables used for sensitive configuration
- [ ] `.gitignore` covers `.env`, credential files, key files

#### 2. Input Validation
- [ ] All external input is validated and sanitized
- [ ] Type checking on all user-supplied data
- [ ] Length limits enforced on string inputs
- [ ] Allowlist validation preferred over denylist

#### 3. Injection Prevention
- [ ] No string concatenation in queries (SQL, NoSQL, GraphQL)
- [ ] Parameterized queries or ORM used consistently
- [ ] No `eval()`, `exec()`, `Function()` with user input
- [ ] Command injection: no unsanitized input in shell commands

#### 4. Authentication & Authorization
- [ ] Auth checks on every privileged endpoint
- [ ] No broken access control (IDOR, privilege escalation)
- [ ] Session management follows best practices
- [ ] Token expiration and rotation implemented

#### 5. XSS Prevention
- [ ] Output encoding applied in all templates
- [ ] Content-Security-Policy headers configured
- [ ] No `dangerouslySetInnerHTML` or equivalent without sanitization
- [ ] User content rendered safely in all contexts (HTML, JS, CSS, URL)

#### 6. CSRF Protection
- [ ] Anti-CSRF tokens on state-changing operations
- [ ] SameSite cookie attribute set
- [ ] Origin/Referer header validation

#### 7. Rate Limiting
- [ ] Rate limits on authentication endpoints
- [ ] Rate limits on resource-intensive operations
- [ ] API rate limiting with appropriate quotas

#### 8. Sensitive Data Exposure
- [ ] No sensitive data in logs
- [ ] No sensitive data in error messages
- [ ] Encryption at rest for sensitive storage
- [ ] TLS enforced for data in transit
- [ ] No sensitive data in URL parameters

#### 9. Dependency Security
- [ ] No known vulnerable dependencies (check CVE databases)
- [ ] Dependencies pinned to specific versions
- [ ] Lock file present and up to date
- [ ] Minimal dependency footprint

#### 10. Configuration Security
- [ ] Debug mode disabled in production
- [ ] Appropriate CORS configuration
- [ ] Security headers present (HSTS, X-Frame-Options, etc.)
- [ ] Error handling doesn't leak stack traces

### Step 3: Risk Classification
For each finding, classify severity:
- **Critical**: Exploitable now, leads to data breach or RCE
- **High**: Exploitable with some effort, significant impact
- **Medium**: Requires specific conditions, moderate impact
- **Low**: Minor issue, minimal impact
- **Informational**: Best practice suggestion

### Step 4: Report
Output findings in this format:
```
## Security Review Results

### [CRITICAL/HIGH/MEDIUM/LOW] Title
- **File**: path/to/file:line
- **Issue**: Description of the vulnerability
- **Impact**: What an attacker could achieve
- **Fix**: Specific remediation steps
```

## Rationalizations to Reject
- "We'll fix it later" — security debt compounds; fix now
- "It's internal only" — internal networks get compromised; defense in depth
- "Nobody would find this" — security through obscurity is not security
- "The framework handles it" — verify, don't assume
