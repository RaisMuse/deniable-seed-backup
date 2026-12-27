# Specification v1 (frozen)

Any implementation following this specification recovers files generated
by any other, forever. Algorithm changes require a v2 with a different
file size (the file carries no version or parameters).

## Definitions

- **Phrase:** 24 words from the English BIP39 list (2048 words), with a
  valid checksum. Encodes 32 bytes of entropy (256 bits) + 8 checksum
  bits (first byte of SHA-256(entropy)).
- **Password:** text of any length and characters, NFC-normalised,
  UTF-8 encoded. No minimum, no maximum.
- **KDF:** PBKDF2-HMAC-SHA256, 4,000,000 iterations, 32-byte output.

## Deterministic mode (32 bytes)

```
salt = "deniable-24words-v1"          (UTF-8)
key  = PBKDF2-HMAC-SHA256(password, salt, 4000000, 32)
file = entropy XOR key                (32 bytes, no header)
```

Same words + same password always generate the same file, byte for byte.

## Salted mode (48 bytes, recommended)

```
random_salt = 16 bytes from a cryptographically secure generator
salt = "deniable-24words-v1:" + hex(random_salt)   (UTF-8, lowercase hex)
key  = PBKDF2-HMAC-SHA256(password, salt, 4000000, 32)
file = random_salt || (entropy XOR key)            (48 bytes)
```

## Recovery

Inverts the XOR with the key derived from the given password and rebuilds
the 24 words from the resulting entropy, recomputing the BIP39 checksum.
That is why **any password produces a valid phrase**; only the original
password produces the original phrase. There is no authentication and no
error detection — by design.

## Test vectors (disposable phrases, no value)

Deterministic mode:

| Phrase | Password | File (hex) |
|---|---|---|
| `abandon` ×23 + `art` | `1234567` | `73eef6003329452687c9d0f5eceb6b35a6d16aa24084ff0a265d0a1b697e5cd4` |
| `ship cushion range mixture grit custom paper antenna charge remind violin alone attack elegant robot barely reveal document green wish festival antique rookie ribbon` | `teste123` | `7c81a7105f3672924bf279b5b2f691fe1e227053f5329c6560049a55693f44bc` |

A wrong password (`1234567x` on vector 1) generates, for example:
`island predict wisdom bamboo divorce tobacco imitate kind noble estate
table door problem pill rare position busy awake team waste holiday grape
spread swing` — a valid phrase, unrelated to the original.
