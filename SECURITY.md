# Security Policy for Swxtch

## Reporting Security Vulnerabilities

**DO NOT** open public GitHub issues for security vulnerabilities.

### How to Report

**Email:** security@swxtch-project.example.com

**PGP Key:** Available at `/security-public-key.asc`

**Include in your report:**
- Vulnerability description
- Affected component(s)
- Reproduction steps
- Proof of concept (optional but helpful)
- Impact assessment
- Suggested fix (optional)

### Response Timeline

- **24 hours:** Initial confirmation of receipt
- **72 hours:** Acknowledgment and severity assessment
- **7 days:** Initial mitigation plan
- **30 days:** Coordinated disclosure deadline (unless extended)

---

## Security Standards

### Cryptographic Requirements

✅ **MUST:**
- Use cryptography.io (not homemade crypto)
- Use secrets module for random generation (not random module)
- Use PBKDF2 with 480,000+ iterations
- Use timing-resistant comparisons (secrets.compare_digest)
- Implement proper key derivation (HKDF or PBKDF2)
- Verify authentication tags (HMAC, AES-GCM, etc)

❌ **MUST NOT:**
- Hardcode cryptographic parameters
- Derive keys from public data (like wallet addresses)
- Use weak RNG (Python random module)
- Implement custom crypto algorithms
- Use timing-sensitive string comparisons for secrets

### File Permission Requirements

✅ **MUST:**
- Crypto keys: 0o600 (read/write owner only)
- Crypto directories: 0o700 (rwx owner only)
- Config files with secrets: 0o600
- Log directories: 0o700

❌ **MUST NOT:**
- Store secrets in world-readable locations
- Use default umask for sensitive files
- Store keys in /var/log or other shared directories

### Data Privacy Requirements

✅ **MUST:**
- Hash sensitive identifiers (MAC addresses, IPs)
- Use timing-resistant comparisons
- Round timestamps to hour granularity (or coarser)
- Avoid storing wallet addresses in plaintext
- Encrypt sensitive logs

❌ **MUST NOT:**
- Log plaintext MAC addresses
- Log sub-minute timestamps for correlation
- Expose payment information in outputs
- Store unencrypted credentials on disk

### Code Review Requirements

All security-related changes require:
- [ ] At least 2 security team approvals
- [ ] All automated tests passing (15/15)
- [ ] Code quality checks passing
- [ ] No new secrets introduced
- [ ] Documentation updated

---

## Security Testing

### Automated Tests

**Required Test Suite:** `security_verification_suite.py`

```bash
python security_verification_suite.py
# Must pass 15/15 tests before merge
```

**CI/CD Pipeline:**
- Runs on every push to security/* and main
- Runs weekly security scan
- Runs bandit, trivy, and custom security checks

### Manual Security Review

Each security PR gets:
1. Code review by security team
2. Threat modeling session
3. Architecture review
4. Cryptographic assessment
5. Penetration testing (if applicable)

---

## Security Advisories

### Process

1. Vulnerability discovered and reported
2. Issue triaged and severity assigned
3. Fix implemented and tested
4. Security advisory prepared
5. Coordinated disclosure to stakeholders
6. Public announcement

### Advisory Format

```
Title: [COMPONENT] - [VULNERABILITY]
Severity: [Critical|High|Medium|Low]
Affected Versions: [list]
Fixed Version: [version]
CVSS Score: [score]
Description: [details]
Workaround: [temporary mitigation]
Timeline: [discovery → fix → announcement]
```

---

## Dependencies & Supply Chain

### Dependency Security

✅ **MUST:**
- Use established, well-maintained packages only
- Review dependencies for security issues
- Keep dependencies updated
- Monitor for advisories (GitHub Dependabot)
- Use exact version pins where possible

❌ **MUST NOT:**
- Use abandoned packages
- Use packages with known CVEs
- Use unvetted third-party crypto libraries
- Trust unverified package signatures

### Vendor Management

- Dependencies tracked in `requirements.txt`
- Monthly dependency audit
- Dependabot enabled for automatic checks
- Security advisories reviewed immediately

---

## Secure Development Practices

### Git Workflow

1. Create feature branch from main
2. Make changes with security review
3. Push to feature branch
4. Create PR with security template
5. Pass all automated checks
6. Get security team approval
7. Merge to main
8. Tag release

### Commit Hygiene

✅ **DO:**
- Sign commits with GPG
- Use meaningful commit messages
- Reference security issues in commits
- Squash insignificant commits

❌ **DON'T:**
- Commit secrets (even if later removed)
- Commit unreviewed code
- Commit without tests passing
- Use generic commit messages

### Testing Requirements

**All PRs must include:**
- Unit tests for new functionality
- Security tests via `security_verification_suite.py`
- Integration tests if applicable
- All existing tests must pass

---

## Deployment Security

### Pre-Deployment Checklist

- [ ] All tests passing (CI/CD green)
- [ ] Security review approved
- [ ] No new vulnerabilities
- [ ] Documentation updated
- [ ] Deployment guide verified
- [ ] Rollback plan prepared

### Deployment Steps

1. Deploy to staging environment
2. Run security verification suite
3. Run penetration testing (if applicable)
4. Get ops approval
5. Deploy to production
6. Monitor for issues
7. Keep backup for rollback

### Monitoring

Post-deployment:
- Monitor security logs for anomalies
- Watch for unauthorized access attempts
- Track license activation anomalies
- Monitor CPU/memory for resource exhaustion
- Alert on boot verification failures

---

## Incident Response

### Security Incident Response Plan

**Discovery:**
- Alert security team immediately
- Do NOT publicly disclose yet
- Gather evidence and logs
- Assess impact and scope

**Containment:**
- Stop bleeding (revoke compromised credentials/licenses)
- Prevent lateral movement
- Preserve forensic evidence

**Mitigation:**
- Develop fix
- Test extensively
- Deploy fix
- Verify mitigation effective

**Disclosure:**
- Notify affected users/stakeholders
- Publish security advisory
- Post-mortem analysis
- Implement preventive measures

---

## Security Contact

**Primary:** security@swxtch-project.example.com

**PGP Key:** 
```
-----BEGIN PGP PUBLIC KEY BLOCK-----
[Key data here]
-----END PGP PUBLIC KEY BLOCK-----
```

**Alternative:** GitHub Security Advisory (Embargo mode)

---

## References

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP Secure Coding Practices](https://owasp.org/www-community/controls/Secure_Coding_Practice)
- [CWE Top 25](https://cwe.mitre.org/top25/)
- [Python Security Best Practices](https://python.readthedocs.io/en/latest/library/security_warnings.html)
- [NIST Cryptographic Standards](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf)

---

**Last Updated:** 2026-12-29
**Policy Version:** 1.0.0
**Status:** ✅ ACTIVE
