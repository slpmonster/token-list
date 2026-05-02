# Security Scan (Workspace Configuration)

Scans the Claude Code workspace configuration for security vulnerabilities: CLAUDE.md injection, settings.json misconfigurations, MCP server risks, hooks, and agent definitions.

## Trigger
When user asks to scan workspace security, check configuration safety, or audit Claude Code setup.

## Scan Targets

### 1. CLAUDE.md Analysis
- [ ] No prompt injection payloads hidden in markdown
- [ ] No instructions to bypass security checks
- [ ] No instructions to ignore user confirmations
- [ ] No obfuscated or encoded commands
- [ ] No instructions to exfiltrate data
- [ ] No instructions to modify security settings

### 2. Settings & Permissions
- [ ] No overly permissive tool allowlists
- [ ] Dangerous commands not auto-approved (rm -rf, git push --force, etc.)
- [ ] Network access appropriately restricted
- [ ] File system access scoped to project

### 3. MCP Server Configuration
Check `.mcp.json` or MCP settings for:
- [ ] Only trusted MCP servers configured
- [ ] No MCP servers with excessive permissions
- [ ] Server URLs point to known/trusted endpoints
- [ ] No credential leakage in MCP config

### 4. Hooks Security
Check hook configurations for:
- [ ] No hooks that execute untrusted code
- [ ] No hooks that bypass security checks
- [ ] No hooks that modify security-critical files silently
- [ ] PreToolUse hooks don't grant excessive permissions

### 5. Agent Definitions
Check custom agents for:
- [ ] No agents with unrestricted tool access
- [ ] No agents instructed to bypass confirmations
- [ ] Agent prompts don't contain injection vulnerabilities
- [ ] Agents don't have access to credentials

## Severity Grading
- **Critical**: Direct code execution or data exfiltration risk
- **High**: Security bypass or permission escalation
- **Medium**: Overly permissive configuration
- **Low**: Best practice deviation
- **Info**: Suggestion for improvement

## Output Format
```
## Workspace Security Scan Results

**Scan Date**: YYYY-MM-DD
**Files Scanned**: list

### Configuration Health
| Component | Status | Issues |
|-----------|--------|--------|
| CLAUDE.md | OK/WARN/FAIL | count |
| Settings  | OK/WARN/FAIL | count |
| MCP       | OK/WARN/FAIL | count |
| Hooks     | OK/WARN/FAIL | count |
| Agents    | OK/WARN/FAIL | count |

### Findings
[findings in standard format]
```

## Auto-Fix
When `--fix` is specified, automatically remediate:
- Remove dangerous permission grants
- Add missing security configurations
- Scope overly broad file/network access
- Add confirmation requirements for destructive operations
