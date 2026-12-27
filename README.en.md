# 24 Words — deniable BIP39 seed backup

[Português](README.md) · **English**

> **Status: experimental. Do not use with funds you cannot lose before
> testing the full generate → recover cycle with the right and a wrong
> password, and reading the threat model below.**

Your 24 words + a password generate a tiny file (32 or 48 bytes). Later,
the file + the password generate the words back. **Any password generates
24 valid BIP39 words — only the right one generates yours.** There is no
wrong-password error, because there is no verification at all: this is
deniable encryption applied to seed backup.

## Safe use

1. Download `ferramenta-24-palavras.html` and **verify the SHA-256** in
   [SHA256SUMS](SHA256SUMS).
2. Open the file **offline** (airplane mode) on a trusted device. Never
   type your words into a hosted website — including this project's page,
   which is download-only.
3. Generate the file (**salted mode**, the default), keep copies in two
   different places, and **test recovery immediately**.
4. Write a wallet identifier (fingerprint or first address) next to the
   backup so you can verify future recovery. It does not reveal the words.
5. Lose the file or forget the password = lose access. There is no reset.

No-browser alternative: `recuperar.py` (Python 3, standard library only),
interchangeable with the HTML tool.

## How it works

- 24 BIP39 words (English) = 32 bytes of entropy + checksum.
- Key = PBKDF2-HMAC-SHA256(password, salt, 4,000,000 iterations, 32 bytes).
- File = entropy XOR key. No header, no authentication.
- Salted mode (48 bytes): random 16-byte salt prefixed.
- Deterministic mode (32 bytes, advanced): fixed salt; same words + same
  password always produce the same file — and one precomputed password
  table attacks every user. Prefer salted mode.

Frozen specification and test vectors: [SPEC.md](SPEC.md) (Portuguese).
Audit and known limits: [AUDITORIA.md](AUDITORIA.md) (Portuguese).

## Threat model — what this does and does not protect

**Protects:** whoever finds only the file cannot read the words or prove
which phrase is real; a password surrendered under coercion opens some
valid wallet.

**Does not protect against:**

- **Weak or reused passwords.** The weakest link. The strength meter
  assumes randomness; words, names, dates or leaked passwords are worth
  far less.
- **Compromised devices.** Malware, keyloggers, screen recording or
  cloud-synced clipboards defeat any design.
- **Attackers who know your addresses.** They can generate candidate
  phrases and check on-chain balances.
- **Loss.** No file or no password, no recovery.
- **Coercion that does not believe the decoy.** The math denies proof,
  not suspicion.

For large amounts, also consider a BIP39 passphrase, Seed XOR, SLIP39 or
multisig — this project is a backup layer, not a wallet.

## Licence

MIT — see [LICENSE](LICENSE).
