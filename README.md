# 24 Palavras — backup negável de seed BIP39

**Português** · [English](README.en.md)

> **Status: experimental. Não use com valores que você não pode perder sem
> antes testar o ciclo completo gerar → recuperar com senha certa e errada,
> e ler o modelo de ameaça abaixo.**

Suas 24 palavras + uma senha geram um arquivo minúsculo (32 ou 48 bytes).
Depois, o arquivo + a senha geram as palavras de volta. **Qualquer senha gera
24 palavras BIP39 válidas** — só a senha certa gera as suas. Não existe erro
de senha, porque não existe verificação nenhuma: é criptografia negável
(*deniable encryption*) aplicada ao backup da seed.

## Como usar (com segurança)

1. Baixe `ferramenta-24-palavras.html` e **verifique o hash SHA-256**
   publicado na release.
2. Abra o arquivo **offline** (modo avião), num aparelho confiável.
   Nunca digite suas palavras num site hospedado — nem neste projeto, se um
   dia houver uma página de demonstração.
3. Gere o arquivo (modo **com sal**, o padrão), guarde cópias em dois lugares
   diferentes e **teste a recuperação na hora**.
4. Anote junto do backup um identificador da carteira (fingerprint ou
   primeiro endereço) para conferir na recuperação futura. Isso não revela
   as palavras.
5. Perdeu o arquivo ou esqueceu a senha = perdeu o acesso. Não há reset.

Alternativa sem navegador: `recuperar.py` (Python 3, só biblioteca padrão),
intercambiável com o HTML.

## Como funciona

- 24 palavras BIP39 (inglês) = 32 bytes de entropia + checksum.
- Chave = PBKDF2-HMAC-SHA256(senha, sal, 4.000.000 iterações, 32 bytes).
- Arquivo = entropia XOR chave. Sem cabeçalho, sem autenticação.
- Modo com sal (48 bytes): sal aleatório de 16 bytes prefixado.
- Modo determinístico (32 bytes, avançado): sal fixo; mesmas palavras +
  mesma senha geram o mesmo arquivo — e uma tabela pré-calculada de senhas
  serve contra todos os usuários. Prefira o modo com sal.

Especificação congelada e vetores de teste: [SPEC.md](SPEC.md).
Auditoria e limites conhecidos: [AUDITORIA.md](AUDITORIA.md).

## Modelo de ameaça — o que isto protege e o que não protege

**Protege:** quem encontra só o arquivo não lê as palavras nem prova qual
frase é a verdadeira; uma senha entregue sob coerção abre uma carteira
válida qualquer.

**Não protege:**

- **Senha fraca ou reusada.** É o elo fraco. O medidor estima força
  supondo aleatoriedade; palavra, nome, data ou senha já vazada valem
  muito menos.
- **Aparelho comprometido.** Malware, keylogger, gravação de tela ou
  clipboard sincronizado na nuvem derrotam qualquer desenho.
- **Ataque com endereços conhecidos.** Quem tem o arquivo pode gerar
  frases candidatas e conferir saldos on-chain.
- **Perda.** Sem arquivo ou sem senha, não há recuperação.
- **Coerção que não acredita no isca.** A matemática nega a prova, não a
  suspeita.

Para valores altos, considere também passphrase BIP39, Seed XOR, SLIP39 ou
multisig — este projeto é uma camada de backup, não uma carteira.

## Licença

MIT — veja [LICENSE](LICENSE).
