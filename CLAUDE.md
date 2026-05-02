# Token List — Project Memory

## Overview
Solana token list registry. Maintains validated token metadata (addresses, symbols, decimals, logos) used across the Solana ecosystem.

## Security Posture
This project is a **supply-chain critical** registry — malicious token entries can lead to phishing, spoofing, and fund theft. Every change must be treated as a potential attack vector.

### Threat Model
- **Token impersonation**: attacker submits metadata mimicking a legitimate token
- **Logo substitution**: swapping logo URLs to phishing domains
- **Address collision**: submitting similar-looking addresses to confuse users
- **Dependency poisoning**: compromised npm packages in the build pipeline
- **CI/CD manipulation**: malicious GitHub Actions or workflow changes

## Key Commands
```bash
yarn install          # install dependencies
yarn build            # build the project
yarn test             # run tests
./validate.sh         # validate token list
yarn lint             # run linter
```

## Critical Rules
- NEVER approve token entries without verifying the on-chain mint address
- NEVER merge changes to token metadata without review
- ALL logo URLs must point to verified, trusted domains
- Validate JSON schema compliance before any merge
- Check for duplicate or near-duplicate symbol/name entries

## Security Skills Available
- `/security-review` — OWASP-based 10-point security checklist
- `/variant-analysis` — find similar vulnerabilities across the codebase
- `/differential-review` — multi-phase security code review
- `/supply-chain-audit` — dependency and supply chain risk analysis
- `/static-analysis` — Semgrep/CodeQL automated scanning
- `/security-scan` — workspace configuration security scan

## File Structure
```
src/           — source code, token list schemas, validators
automerge/     — auto-merge logic for PRs
.github/       — CI/CD workflows, issue templates
assets/        — token logos and images
.claude/       — Claude Code skills, agents, configuration
```
