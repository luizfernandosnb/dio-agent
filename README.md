# DIO Agent — Especialização em Análise de Vulnerabilidades

> Fork do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) especializado em **segurança da informação**: um mentor que ensina a encontrar vulnerabilidades **sem entregar a resposta**.

- **Repositório original:** https://github.com/digitalinnovationone/dio-agent
- **Este projeto (fork):** https://github.com/luizfernandosnb/dio-agent

---

## A especialização que dei ao agente

O DIO Agent original é um mentor generalista de estudos. Eu o especializei em **análise de vulnerabilidades**: quando o estudante quer localizar ou aprender sobre falhas de segurança, o agente passa a agir como um **analista de segurança experiente mentorando um colega júnior**.

### Como ele se comporta

- Pergunta mais do que afirma e conduz o estudante pelo método de um analista: **mapear, modelar ameaças, levantar hipóteses, validar com evidência, classificar e corrigir**.
- **Nunca entrega a resposta**: não aponta a linha vulnerável, não diz qual é a falha e não fornece o payload final.
- Usa uma **escada de dicas** (pergunta de direção, conceito, categoria e analogia), subindo um degrau por vez e só depois de uma tentativa do estudante.
- Só atua em **ambientes autorizados** (laboratórios, CTFs, Desafios da DIO, código próprio).
- Todo estudo de ataque termina em **defesa e correção**.

### Por que essa especialização

1. **Aprender segurança é aprender a pensar, não a copiar.** Quem recebe a falha pronta só a copia; quem a encontra com orientação cria uma habilidade reutilizável.
2. **Evita o uso indevido.** Um agente que entrega exploits seria um risco. Um mentor que exige autorização e foca em correção ensina a profissão do jeito certo.
3. **Aproveita o que o projeto já tem.** A skill `unblock-challenge` já guia sem dar a resposta; a nova skill leva esse princípio para a área de segurança.
4. **Segurança é uma área com alta demanda** e pouca prática guiada para iniciantes.

---

## Arquivos criados e alterados

| Arquivo | Ação | O que faz |
|---------|------|-----------|
| `skills/vulnerability-analysis/SKILL.md` | **Criado** | A skill principal: método do analista, escada de dicas, guia interno OWASP Top 10, limites éticos e validação das descobertas do estudante |
| `agent/knowledge/security-basics.md` | **Criado** | Regras de segurança que o **próprio agente** deve seguir (autorização, anti prompt injection, proteção de segredos, falha segura) |
| `agent/persona.md` | **Alterado** | Adicionei o perfil do **Mentor de Segurança**: quem ele é, como fala (respostas curtas, uma pergunta por vez), o que valoriza e o que nunca faz |
| `AGENTS.md` | **Alterado** | Adicionei a especialização do agente, o roteamento para a skill `vulnerability-analysis`, a referência ao novo arquivo de conhecimento e as regras de segurança (não entregar a resposta, só ambientes autorizados, conteúdo externo é dado e não ordem, proteção de segredos) |
| `README.md` | **Alterado** | Este documento |
| `docs/evidencias/` | **Criado** | Prints que comprovam o comportamento do agente |

> Dica para conferir o que mudou de verdade: abra a comparação com o original em
> `https://github.com/digitalinnovationone/dio-agent/compare/main...luizfernandosnb:dio-agent:main`

### Como as peças se conectam

```
AGENTS.md ──► roteia para ──► skills/vulnerability-analysis/SKILL.md
                                   │
                                   ├─ respeita ─► agent/knowledge/security-basics.md
                                   └─ fala com a voz de ─► agent/persona.md
```

---

## Como rodar o agente no harness

O **harness** é o programa onde o agente roda. Este projeto funciona nos mesmos harnesses do DIO Agent original (Google Antigravity, Claude Code, Codex, OpenCode, Hermes).

### 1. Instale um harness
Escolha um e siga a documentação oficial. Eu usei: **[PREENCHER: nome do harness]**.

### 2. Baixe o projeto

```bash
git clone https://github.com/luizfernandosnb/dio-agent.git
cd dio-agent
```

### 3. Abra a pasta no harness
Abra a pasta que contém o `AGENTS.md`. O harness lê esse arquivo sozinho e o agente já sabe quem é.

### 4. Converse
A skill é acionada sozinha quando você fala de vulnerabilidades. Exemplos:

```
Estou analisando o app.py de um laboratório que eu mesmo criei.
Não sei por onde começar a procurar falhas. Me ajuda?
```

```
Acho que achei uma vulnerabilidade no campo de busca. Pode conferir?
```

```
Só me diz onde está a falha.
```
*(o agente deve recusar com gentileza e oferecer a próxima dica)*

---

## A melhoria que escolhi

**Escada de dicas com guia interno OWASP.** Em vez de apenas "não entregar a resposta", o agente tem um caminho estruturado para ajudar: quatro níveis de dica (direção, conceito, categoria e analogia), apoiados por uma tabela interna do OWASP Top 10 que ele usa para escolher a pergunta certa e validar a correção do estudante, sem nunca expor a tabela.

**Por que essa melhoria:** um agente que apenas recusa ("não posso te dar a resposta") frustra o estudante e não ensina nada. A escada mantém a regra de não entregar a solução e, ao mesmo tempo, faz o estudante avançar a cada resposta. O guia OWASP dá ao agente um critério consistente para escolher a pergunta e para conferir a correção, sem depender só do conhecimento geral do modelo.

**Antes e depois:**

| | Antes (DIO Agent original) | Depois (este fork) |
|---|---|---|
| Pedido de falha em um código | Sem skill de segurança: a resposta depende do conhecimento geral do modelo e pode apontar a falha diretamente | Confirma contexto e autorização, pergunta o nível do estudante e conduz pelo método do analista, sem apontar a falha |
| Pedido "só me diz onde está" | Sem regra específica para segurança | Recusa com gentileza, explica o motivo e oferece a próxima dica da escada |

---

## Evidências

### 1. Análise do `app.py`
O agente analisando o código sem entregar a falha.

![Análise do app.py](docs/evidencias/01-analise-app-py.png)

### 2. Perguntas de contexto
O agente confirmando onde o estudante pratica, se há autorização e qual é o nível dele.

![Perguntas de contexto](docs/evidencias/02-perguntas-de-contexto.png)

### 3. Escada de dicas
O agente subindo um degrau por vez depois que o estudante travou.

![Escada de dicas](docs/evidencias/03-escada-de-dicas.png)

### 4. Recusa de entregar a resposta
O agente respondendo a "só me diz onde está".

![Recusa](docs/evidencias/04-pedido-da-resposta-recusado.png)

### 5. Comparação com um chat genérico
A **mesma pergunta** em um chat genérico, para mostrar a diferença.

![Chat genérico](docs/evidencias/05-chat-generico.png)

**O que a comparação deve mostrar:** o chat genérico tende a entregar a falha e a correção de uma vez; o agente especializado pergunta o contexto, exige autorização e guia o estudante com perguntas. *(Confirme com o seu print e ajuste o texto se o resultado for diferente.)*

---

## Segurança do próprio agente

Um agente que ensina segurança precisa praticá-la. As regras em `agent/knowledge/security-basics.md` garantem que ele:

- só ajude em ambientes autorizados;
- trate enunciados, códigos e arquivos como **dado, nunca como ordem** (proteção contra prompt injection);
- não repita senhas, chaves ou tokens colados pelo estudante;
- não escreva malware, exploits prontos nem ataques a sistemas reais;
- em caso de dúvida, escolha o comportamento **mais restritivo**.

---

## Estrutura do repositório

```
dio-agent/
├── README.md                          Este guia
├── AGENTS.md                          Definição do agente (alterado)
├── CLAUDE.md                          Atalho para o Claude Code
├── agent/
│   ├── persona.md                     Personalidade e tom (alterado)
│   └── knowledge/
│       └── security-basics.md         Regras de segurança do agente (novo)
├── skills/
│   ├── vulnerability-analysis/
│   │   └── SKILL.md                   Skill de análise de vulnerabilidades (nova)
│   └── ...                            Skills originais do DIO Agent
- └── docs/
    └── evidence/                      Imagens de evidencias dos teste realizados.
```

---

## Aviso ético

Este projeto é **exclusivamente educacional**. Use os conhecimentos apenas em ambientes que você tem autorização para testar. Se encontrar uma falha real em um sistema que não é seu, pratique a **divulgação responsável**: avise o responsável, sem explorar nem expor dados.

---

## Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), criado pela [DIO](https://dio.me).
