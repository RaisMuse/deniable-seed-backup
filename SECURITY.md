# Security policy

This project deals with seed-phrase backups. Flaws here can cost real
money for whoever uses it — report responsibly.

## How to report

- Do **not** open a public issue with exploitable details before private
  contact with the maintainers.
- Send a description, impact and a reproducible example **with disposable
  test phrases** — never with real words, passwords or files.
- Allow a reasonable time for a fix before public disclosure.

## Scope

- Correctness of the algorithm and the implementations (HTML and Python).
- Divergence between implementations or from the specification (SPEC.md).
- Data leakage by the tool (network, storage, clipboard).
- Misleading security claims in the interface or documentation.

## Out of scope

- Weak passwords chosen by the user (documented in the README/AUDIT).
- Compromised devices, malware, physical coercion.
- Loss of the file or a forgotten password (no recovery, by design).

## Verifying releases

Each release publishes the SHA-256 of `24-words-tool.html`. Check the
hash before use and run the tool offline. Never type real words into a
hosted page.
