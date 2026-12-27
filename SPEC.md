# Especificação v1 (congelada)

Qualquer implementação que siga esta especificação recupera arquivos gerados
por qualquer outra, para sempre. Mudanças de algoritmo exigem uma v2 com
tamanho de arquivo diferente (o arquivo não carrega versão nem parâmetros).

## Definições

- **Frase:** 24 palavras da lista BIP39 em inglês (2048 palavras), com
  checksum válido. Codifica 32 bytes de entropia (256 bits) + 8 bits de
  checksum (primeiro byte de SHA-256(entropia)).
- **Senha:** texto de qualquer comprimento e caracteres, normalizado em
  NFC, codificado em UTF-8. Sem mínimo nem máximo.
- **KDF:** PBKDF2-HMAC-SHA256, 4.000.000 iterações, saída de 32 bytes.

## Modo determinístico (32 bytes)

```
sal     = "deniable-24words-v1"          (UTF-8)
chave   = PBKDF2-HMAC-SHA256(senha, sal, 4000000, 32)
arquivo = entropia XOR chave             (32 bytes, sem cabeçalho)
```

Mesmas palavras + mesma senha geram o mesmo arquivo, byte a byte.

## Modo com sal (48 bytes, recomendado)

```
sal_aleatorio = 16 bytes de gerador criptograficamente seguro
sal     = "deniable-24words-v1:" + hex(sal_aleatorio)   (UTF-8, hex minúsculo)
chave   = PBKDF2-HMAC-SHA256(senha, sal, 4000000, 32)
arquivo = sal_aleatorio || (entropia XOR chave)         (48 bytes)
```

## Recuperação

Inverte o XOR com a chave derivada da senha informada e reconstrói as 24
palavras da entropia resultante, recalculando o checksum BIP39. Por isso
**qualquer senha produz uma frase válida**; só a senha original produz a
frase original. Não há autenticação nem detecção de erro — por desenho.

## Vetores de teste (frases descartáveis, sem valor)

Modo determinístico:

| Frase | Senha | Arquivo (hex) |
|---|---|---|
| `abandon` ×23 + `art` | `1234567` | `73eef6003329452687c9d0f5eceb6b35a6d16aa24084ff0a265d0a1b697e5cd4` |
| `ship cushion range mixture grit custom paper antenna charge remind violin alone attack elegant robot barely reveal document green wish festival antique rookie ribbon` | `teste123` | `7c81a7105f3672924bf279b5b2f691fe1e227053f5329c6560049a55693f44bc` |

Senha errada (`1234567x` no vetor 1) gera, por exemplo:
`island predict wisdom bamboo divorce tobacco imitate kind noble estate
table door problem pill rare position busy awake team waste holiday grape
spread swing` — frase válida, sem relação com a original.
