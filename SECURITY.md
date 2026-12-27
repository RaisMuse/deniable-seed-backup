# Política de segurança

Este projeto lida com backups de seed phrase. Falhas aqui podem custar
dinheiro real de quem usar — reporte com responsabilidade.

## Como reportar

- **Não** abra issue pública com detalhes exploráveis antes de contato
  privado com os mantenedores.
- Envie a descrição, impacto e um exemplo reproduzível **com frases de
  teste descartáveis** — nunca com palavras, senhas ou arquivos reais.
- Dê um prazo razoável para correção antes de divulgação pública.

## Escopo

- Correção do algoritmo e das implementações (HTML e Python).
- Divergência entre implementações ou da especificação (SPEC.md).
- Vazamento de dados pela ferramenta (rede, armazenamento, clipboard).
- Avisos de segurança enganosos na interface ou documentação.

## Fora de escopo

- Senha fraca escolhida pelo usuário (documentado no README/AUDITORIA).
- Aparelho comprometido, malware, coerção física.
- Perda do arquivo ou esquecimento da senha (sem recuperação, por desenho).

## Verificação de releases

Cada release publica o SHA-256 de `ferramenta-24-palavras.html`. Confira o
hash antes de usar e rode a ferramenta offline. Nunca digite palavras reais
numa página hospedada.
