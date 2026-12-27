# Auditoria de segurança — ferramenta 24 palavras

Data: 27 dez 2026 · Escopo: `ferramenta-24-palavras.html` e `recuperar.py`
Método: revisão manual do desenho e do código, testes de ida-e-volta nos dois
modos, vetores oficiais de SHA-256/PBKDF2, simulação de contexto sem WebCrypto.

## Resumo executivo

O desenho é sólido no que promete: sem autenticação, qualquer senha gera uma
frase BIP39 válida e só a senha certa gera a original. Os riscos reais não
estão no XOR nem no SHA-256 — estão em (1) força da senha escolhida por
humanos, (2) modo determinístico com sal fixo, (3) ausência de qualquer
verificação de integridade (por desenho, mas com consequências de uso),
(4) segurança do aparelho onde as palavras são digitadas e (5) confiança no
arquivo HTML publicado. Nenhum desses é "bug" no sentido clássico; são
propriedades que precisam ser tratadas com padrão seguro, avisos honestos e
processo de publicação verificável.

## Falhas e problemas, por severidade

### Alta

1. **Senha humana é o elo fraco, e o medidor superestima.**
   O medidor usa modelo de alfabeto (pool^comprimento), que supõe senha
   aleatória. Senhas reais têm palavras, nomes, datas, padrões de teclado e
   reuso — um atacante testa listas de senhas vazadas e regras de mutação
   antes de força bruta pura. Uma senha "forte" no medidor pode cair em
   segundos se já vazou em outro site.
   *Correção:* heurísticas adicionais no medidor (senhas comuns, repetições,
   sequências, anos), texto explícito de que é estimativa otimista, e
   confirmação explícita para gerar com senha fraca. Ideal futuro: estimador
   estilo zxcvbn.

2. **Modo determinístico permite tabela pré-calculada universal.**
   Sal fixo + sem aleatoriedade = uma única tabela de senhas candidatas serve
   contra o arquivo de qualquer usuário, para sempre. Para uso pessoal
   consciente é aceitável; como padrão de um produto público, não.
   *Correção:* modo com sal como padrão na versão pública; determinístico
   rotulado como avançado/legado, com o aviso na tela.

3. **Sem integridade: erro silencioso em tudo.**
   Por desenho não há autenticação. Consequências: senha digitada errada na
   geração (confirmada duas vezes com o mesmo erro), arquivo corrompido por
   1 bit, hex copiado com um caractere trocado — tudo gera uma frase válida
   e errada, e a pessoa só descobre anos depois, sem as palavras originais.
   *Correção:* fluxo guiado de verificação logo após gerar (recuperar na hora
   e conferir), botão mostrar/ocultar senha, e recomendação de anotar junto
   do backup um identificador da carteira (fingerprint/primeiro endereço)
   para conferir na recuperação. O identificador não revela as palavras.

4. **Confiança no HTML publicado (cadeia de suprimento).**
   Quem baixar a ferramenta precisa ter certeza de que o arquivo não foi
   adulterado — um HTML malicioso idêntico roubaria as palavras. Se um dia
   houver versão hospedada em site, o servidor pode servir JS diferente a
   cada visita; usar com seed real em página hospedada deve ser
   explicitamente desaconselhado.
   *Correção:* publicar com hash SHA-256 do arquivo em cada release, releases
   assinadas, código-fonte legível no repositório, instruções de verificar o
   hash e usar offline. Nunca pedir seed em site.

### Média

5. **PBKDF2 é amigável a GPU/ASIC.** 4 milhões de iterações encarecem, mas
   placas de vídeo testam ordens de magnitude mais rápido que um celular.
   Argon2id (memória-dura) seria o KDF moderno ideal, mas não existe no
   WebCrypto; embutir WASM aumenta tamanho e superfície de auditoria.
   *Decisão registrada:* manter PBKDF2 nativo/auditável por ora; reavaliar
   Argon2id numa v2 com formato de arquivo distinto.

6. **Sem versionamento no arquivo.** O arquivo não carrega versão nem
   parâmetros (por desenho). Se um dia mudarmos iterações ou KDF, arquivos
   antigos e novos serão indistinguíveis pelo conteúdo — só pelo tamanho
   (32/48 bytes). Qualquer v2 precisa de tamanho diferente ou marcador
   externo anotado pelo usuário, e a especificação da v1 fica congelada e
   publicada com vetores de teste.

7. **Negabilidade tem limites práticos.** Quem tiver o arquivo pode gerar
   frases candidatas e conferir saldos on-chain se conhecer endereços da
   vítima; a existência da ferramenta e de um arquivo de 32/48 bytes já
   sugere o sistema; uma carteira-isca vazia pode não convencer um coator.
   A matemática nega a prova, não a suspeita.

8. **Aparelho comprometido derrota tudo.** Malware, keylogger, gravação de
   tela, teclado que aprende, área de transferência sincronizada na nuvem,
   backup automático do arquivo gerado, screenshot. O botão "limpar" não é
   apagamento seguro: strings em JS são imutáveis e cópias podem restar na
   memória até o coletor de lixo passar.
   *Correção:* avisos de uso (offline, aparelho confiável, não copiar as
   palavras), e nunca prometer apagamento seguro.

9. **Senha exata demais.** Espaço no fim, Caps Lock, layout de teclado
   diferente e símbolo que muda de lugar entre aparelhos geram outra frase,
   sem aviso. A normalização NFC cobre acentos compostos/decompostos, não o
   resto. Botão mostrar senha e teste de recuperação no aparelho de uso real
   mitigam.

### Baixa / produto

10. **Escopo BIP39 inglês, 24 palavras.** Não aceita 12/18 palavras, outros
    idiomas BIP39, SLIP39 ou seeds não-BIP39 (Electrum etc.). O checksum
    barra a maioria dos enganos, mas a limitação precisa estar clara antes
    de alguém confiar valor.
11. **Perda total sem redundância.** Arquivo perdido ou senha esquecida =
    fim. Não há esquema de limiar (2-de-3). Recomendar cópias em lugares
    distintos e, para valores altos, considerar SLIP39/multisig em vez
    deste sistema.
12. **Quântico.** Grover corta a entropia efetiva da senha pela metade em
    teoria; 7 caracteres mistos (~42 bits) não são nível pós-quântico.
    O medidor já marca isso honestamente a partir de 256 bits.
13. **UX de arquivo no celular.** Download dentro de pré-visualizações pode
    falhar ou salvar em lugar obscuro; nome genérico `arquivo.bin` pode ser
    sobrescrito. Hex/base64 na tela são a reserva; orientar renomear e
    guardar duas cópias.
14. **Implementação própria de SHA-256/PBKDF2 no fallback.** Necessária para
    contextos sem WebCrypto; validada contra vetores oficiais e saída
    byte-idêntica à nativa, mas código criptográfico caseiro exige testes
    automatizados permanentes no repositório (CI) e revisão de terceiros
    antes de recomendar para valores altos.
15. **Sem testes automatizados nem CI ainda.** Hoje os testes foram manuais
    nesta sessão. Publicar exige suíte reproduzível: vetores, ida-e-volta
    nos dois modos, fallback sem WebCrypto, senhas unicode, arquivo
    corrompido, tamanhos inválidos.

## O que já está certo

- Sem rede, sem armazenamento, CSP restritiva no HTML.
- Checksum BIP39 validado na entrada; frases geradas sempre com checksum
  válido, inclusive com senha errada.
- Sal aleatório de 16 bytes com gerador seguro; erro claro se indisponível.
- Confirmação de senha na geração; medidor com teto honesto de 256 bits.
- Especificação completa dentro dos arquivos; recuperação possível sem a
  ferramenta, para sempre.
- Python equivalente e intercambiável, sem dependências.

## Checklist antes de publicar

- [x] Modo com sal como padrão; determinístico como avançado
- [x] Confirmação explícita para senha fraca
- [x] Botão mostrar/ocultar senha
- [x] Fluxo "testar recuperação agora" após gerar
- [x] Heurísticas extras no medidor (comuns, repetições, sequências, anos)
- [ ] README com modelo de ameaça, limites e instruções offline
- [ ] SPEC.md congelada da v1 + vetores de teste públicos
- [ ] SECURITY.md (como reportar falha) e licença
- [ ] Suíte de testes automatizada + CI
- [ ] Release com hash SHA-256 publicado e, se possível, assinatura
- [ ] Revisão independente do código (idealmente de quem entende de cripto)
- [ ] Nome e identidade do projeto; conta/repositório no GitHub
