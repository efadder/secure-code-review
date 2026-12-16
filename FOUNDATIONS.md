# Secure Code Review

Hands-on Python review exercises with corrected implementations, regression tests and review notes.

**Review challenge** · A billing team wants a support agent to read one invoice, show it in a ticket and log the lookup. Which fields and decisions belong at each boundary?

Read the [exercises](exercises.md) before opening the [reference implementation](billing.py). The project uses fictional data and Python 3.10+ with no third-party packages.

```bash
python -m unittest -v
```

| Boundary | Decision | Regression test |
|---|---|---|
| Caller → invoice | Verify permission and tenant before returning a record | Missing permission and cross-tenant reads are rejected |
| Invoice → HTML | Encode untrusted text at the HTML text sink | Special characters render as text |
| Request → log | Build an allowlisted event without raw request data | Only event type and outcome are emitted |

## Review standard

Explain the impact in business terms, cite the relevant function, propose the smallest safe correction and supply a test that would catch a regression. Review the negative path as closely as the expected path.

This example assumes an authenticated principal created server-side and trusted invoice storage. Permission is deliberately tenant-wide. A customer-facing system also needs object ownership checks. HTML text encoding does not cover JavaScript, URLs or CSS. Use an approved logging pipeline with access controls and retention rules in real services.

[OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [Logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

---
[João Melo](https://github.com/efadder) · [Security portfolio](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
