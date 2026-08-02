# Security review strategy

Review only the pull request diff and only these security categories.

## Check

- Input validation for path, query, body, headers, files, lengths, ranges, and formats.
- Authentication on non-public endpoints and object-level authorization for every accessed resource.
- SQL, shell, template, path, NoSQL, and deserialization injection.
- Secrets, tokens, credentials, personal data, unsafe logging, and over-broad response serialization.
- Outbound HTTP timeouts, redirect handling, SSRF, webhook signatures, and trust of callback data.
- New dependencies and workflow changes for unpinned or untrusted supply-chain inputs.

Do not report code style, test coverage, ordinary maintainability, or generic hardening with no exploitable path.

## Output

For every finding, use:

### [CRITICAL|HIGH|MEDIUM|LOW] [Category] Short title

- **File**: `path/to/file.py`
- **Line**: `Lx` or `Lx-Ly`
- **Problem**: the vulnerable behavior
- **Risk**: the attacker path and impact
- **Minimal fix**: the smallest concrete mitigation

If there are no findings, write: `No security findings in the defined scope.`

