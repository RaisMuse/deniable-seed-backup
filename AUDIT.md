# Security audit — 24 Words tool

Date: 27 Dec 2026 · Scope: `24-words-tool.html` and `recover.py`
Method: manual review of the design and code, round-trip tests in both
modes, official SHA-256/PBKDF2 vectors, simulation of a context without
WebCrypto.

## Executive summary

The design is sound at what it promises: with no authentication, any
password generates a valid BIP39 phrase and only the right password
generates the original. The real risks are not in the XOR or the SHA-256
— they are in (1) the strength of passwords humans choose, (2)
deterministic mode with a fixed salt, (3) the absence of any integrity
check (by design, but with usage consequences), (4) the security of the
device where the words are typed and (5) trust in the published HTML
file. None of these is a "bug" in the classic sense; they are properties
that must be handled with a safe default, honest warnings and a
verifiable publishing process.

## Flaws and problems, by severity

### High

1. **The human password is the weak link, and the meter overestimates.**
   The meter uses an alphabet model (pool^length), which assumes a random
   password. Real passwords have words, names, dates, keyboard patterns
   and reuse — an attacker tests leaked-password lists and mutation rules
   before pure brute force. A password that is "strong" on the meter can
   fall in seconds if it leaked on another site.
   *Fix:* extra meter heuristics (common passwords, repetitions,
   sequences, years), explicit text that it is an optimistic estimate,
   and explicit confirmation to generate with a weak password. Future
   ideal: a zxcvbn-style estimator.

2. **Deterministic mode allows a universal precomputed table.**
   Fixed salt + no randomness = a single table of candidate passwords
   works against any user's file, forever. Acceptable for conscious
   personal use; not as the default of a public product.
   *Fix:* salted mode as the default in the public version; deterministic
   labelled advanced/legacy, with the warning on screen.

3. **No integrity: silent errors everywhere.**
   By design there is no authentication. Consequences: a password mistyped
   at generation (confirmed twice with the same mistake), a file
   corrupted by 1 bit, hex copied with one character swapped — all
   generate a valid, wrong phrase, and the person only finds out years
   later, without the original words.
   *Fix:* a guided verification flow right after generating (recover
   immediately and check), a show/hide password button, and a
   recommendation to write a wallet identifier (fingerprint/first
   address) next to the backup to check at recovery time. The identifier
   does not reveal the words.

4. **Trust in the published HTML (supply chain).**
   Whoever downloads the tool must be sure the file was not tampered with
   — an identical-looking malicious HTML would steal the words. If there
   is ever a website-hosted version, the server can serve different JS on
   each visit; using a real seed on a hosted page must be explicitly
   discouraged.
   *Fix:* publish the file's SHA-256 hash with every release, signed
   releases, readable source code in the repository, instructions to
   verify the hash and use it offline. Never ask for a seed on a website.

### Medium

5. **PBKDF2 is GPU/ASIC-friendly.** 4 million iterations raise the cost,
   but graphics cards test orders of magnitude faster than a phone.
   Argon2id (memory-hard) would be the ideal modern KDF, but it does not
   exist in WebCrypto; embedding WASM increases size and audit surface.
   *Recorded decision:* keep native/auditable PBKDF2 for now; re-evaluate
   Argon2id in a v2 with a distinct file format.

6. **No versioning in the file.** The file carries no version or
   parameters (by design). If iterations or KDF ever change, old and new
   files will be indistinguishable by content — only by size (32/48
   bytes). Any v2 needs a different size or an external marker noted by
   the user, and the v1 specification stays frozen and published with
   test vectors.

7. **Deniability has practical limits.** Whoever has the file can generate
   candidate phrases and check on-chain balances if they know the
   victim's addresses; the existence of the tool and of a 32/48-byte file
   already suggests the system; an empty decoy wallet may not convince a
   coercer. The math denies proof, not suspicion.

8. **A compromised device defeats everything.** Malware, keylogger,
   screen recording, a learning keyboard, cloud-synced clipboard,
   automatic backup of the generated file, screenshots. The "clear"
   button is not secure erasure: JS strings are immutable and copies can
   remain in memory until the garbage collector passes.
   *Fix:* usage warnings (offline, trusted device, do not copy the
   words), and never promise secure erasure.

9. **The password is too exact.** A trailing space, Caps Lock, a
   different keyboard layout and a symbol that moves between devices all
   generate another phrase, with no warning. NFC normalisation covers
   composed/decomposed accents, not the rest. A show-password button and
   a recovery test on the real device mitigate this.

### Low / product

10. **English BIP39 scope, 24 words.** Does not accept 12/18 words, other
    BIP39 languages, SLIP39 or non-BIP39 seeds (Electrum etc.). The
    checksum blocks most mistakes, but the limitation must be clear
    before anyone trusts value to it.
11. **Total loss with no redundancy.** Lost file or forgotten password =
    the end. There is no threshold scheme (2-of-3). Recommend copies in
    different places and, for large amounts, consider SLIP39/multisig
    instead of this system.
12. **Quantum.** Grover halves the password's effective entropy in
    theory; 7 mixed characters (~42 bits) are not post-quantum level.
    The meter already marks this honestly from 256 bits.
13. **File UX on phones.** Downloads inside previews can fail or save to
    an obscure place; a generic name like `24-words-backup.bin` can be
    overwritten. The hex/base64 on screen are the fallback; advise
    renaming and keeping two copies.
14. **Hand-rolled SHA-256/PBKDF2 in the fallback.** Needed for contexts
    without WebCrypto; validated against official vectors and
    byte-identical output to the native one, but home-grown cryptographic
    code demands permanent automated tests in the repository (CI) and
    third-party review before recommending it for large amounts.
15. **Automated tests exist; CI pending activation.** The test suite
    (SPEC vectors, round-trips in both modes, wrong-password validity,
    NFC) runs locally and the CI workflow file exists in the repository,
    pending the owner adding it via the GitHub UI (the integration lacks
    workflows permission). Still missing: fallback-without-WebCrypto,
    unicode-password, corrupted-file and invalid-size cases in the suite.

## What is already right

- No network, no storage, restrictive CSP in the HTML.
- BIP39 checksum validated on input; generated phrases always have a
  valid checksum, including with a wrong password.
- Random 16-byte salt from a secure generator; clear error if unavailable.
- Password confirmation at generation; meter with an honest 256-bit cap.
- Full specification inside the files; recovery possible without the
  tool, forever.
- Equivalent, interchangeable Python, no dependencies.

## Pre-publication checklist

- [x] Salted mode as default; deterministic as advanced
- [x] Explicit confirmation for weak passwords
- [x] Show/hide password button
- [x] "Test recovery now" flow after generating
- [x] Extra meter heuristics (common, repetitions, sequences, years)
- [x] README with threat model, limits and offline instructions
- [x] Frozen v1 SPEC.md + public test vectors
- [x] SECURITY.md (how to report a flaw) and licence (MIT)
- [x] Automated test suite; CI workflow file ready, pending the owner
      adding it via the GitHub UI
- [ ] Release with published SHA-256 hash and, if possible, a signature
- [ ] Independent code review (ideally by someone who knows crypto)
- [x] Project name and identity; GitHub account/repository
      (RaisMuse/deniable-seed-backup, GitHub Pages landing page)
