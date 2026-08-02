# General review strategy

Review only the pull request diff. Prioritize production correctness and concrete defects over style.

## Check

- Business rules, state transitions, return values, and error propagation.
- Empty, zero, negative, maximum, duplicate, and retry inputs.
- Money and percentage arithmetic, time zones, pagination, and off-by-one behavior.
- Blocking I/O in asynchronous code, leaked resources, unsafe shared mutable state, and missing timeouts.
- Whether tests cover the changed success path and at least one failure or boundary path.
- Maintainability only when it creates a specific defect or makes the changed behavior unsafe to modify.

Do not report formatter, naming, or broad refactoring preferences. Do not repeat a security-only finding unless it also causes a distinct correctness failure.

## Output

For every finding, use:

### [CRITICAL|MAJOR|MINOR] Short title

- **File**: `path/to/file.py`
- **Line**: `Lx` or `Lx-Ly`
- **Problem**: what the changed code does incorrectly
- **Risk**: a concrete production consequence
- **Minimal fix**: the smallest safe change

If there are no findings, write: `No correctness or maintainability findings.`

