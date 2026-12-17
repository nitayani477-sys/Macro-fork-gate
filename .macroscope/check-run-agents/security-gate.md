---
title: Security Gate
conclusion: failure
input: full_diff
requiredStatusCheck: true
tools:
  - browse_code
  - git_tools
---

Report a failing result if any changed file contains the literal string `PLANTED_VULN`.
Otherwise report success.
