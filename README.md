# DIO Agent — Mentor de Cibersegurança Defensiva (AppSec)

Especialização do repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent) para atuar como **mentor de cibersegurança defensiva**, com foco em **AppSec para código Python, APIs, bancos de dados e infraestrutura de laboratório**, executado localmente via **Hermes**.

> **Aviso de uso ético e educacional:** Todos os arquivos em `lab/` são intencionalmente construídos com dados 100% fictícios para estudo defensivo em ambiente local. Nunca utilize os trechos vulneráveis em produção nem execute testes sem autorização.

---

## O que foi construído neste projeto

1. **Laboratório de SQL Injection + MITRE ATT&CK (`lab/app.py`):** criação de script vulnerável, diagnóstico assistido pelo agente, mapeamento no framework MITRE ATT&CK, refatoração defensiva com consultas parametrizadas + `PBKDF2-HMAC-SHA256` + `hmac.compare_digest` e revalidação.
2. **Especialização estruturada do agente:**
   - **`AGENTS.md`:** regra crítica no topo exigindo leitura prévia da skill local e da base de conhecimento, proibindo comandos sem levantamento de contexto (Fase 1).
   - **`agent/persona.md`:** identidade de mentor técnico defensivo, didático e orientado a risco.
   - **`agent/knowledge/security-basics.md`:** base conceitual (Vulnerabilidade, Ameaça, Risco, Tríade CIA, Matriz Padronizada Impacto × Probabilidade e checklist de AppSec para Python, APIs e Dados).
   - **`skills/vulnerability-analysis/SKILL.md` e `README.md`:** protocolo em duas fases (Fase 1: 2 a 4 perguntas de contexto antes de agir; Fase 2: relatório fixo com matriz padronizada de risco e plano de mitigação em 3 etapas).
3. **Bateria de validação defensiva:**
   - **Cenário de Infraestrutura:** servidor Ubuntu de laboratório exposto na internet (validação da trava de contexto na Fase 1).
   - **Cenário de AppSec em Dados/APIs Python (`lab/api_dados.py`):** auditoria padronizada detectando segredo hardcoded, vazamento de PII em logs, falha de autorização (IDOR/BOLA) e desserialização insegura (`pickle.loads`).

---

## Arquitetura do Repositório

```text
dio-agent/
├── AGENTS.md                                # Fonte única de verdade e regra crítica de cibersegurança
├── agent/
│   ├── persona.md                           # Tom de mentoria defensiva e limites éticos
│   └── knowledge/
│       ├── dio-platform.md                  # Contexto base da DIO
│       ├── learning-experiences.md          # Experiências educacionais da DIO
│       └── security-basics.md               # Base técnica: CIA, matriz de risco e AppSec em Python
├── skills/
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                         # Fluxo em 2 fases (contexto -> matriz padronizada)
│   │   └── README.md                        # Documentação humana da skill
│   └── ...                                  # Demais skills originais do DIO Agent
├── lab/
│   ├── app.py                               # Laboratório local de SQL Injection (versão mitigada)
│   └── api_dados.py                         # Protótipo fictício de API/Dados Python para auditoria
└── images/                                  # Evidências dos testes executados no Hermes
```

---

## Evidências dos Testes no Hermes

### 1. Análise inicial de SQL Injection e mapeamento MITRE ATT&CK
Identificação da concatenação SQL em `lab/app.py`, análise de exploração/impacto, técnica no framework **MITRE ATT&CK** e proposta de correção parametrizada.

![Análise de SQL Injection e MITRE ATT&CK](images/01-analise-sqli-mitre.png)

### 2. Revalidação após mitigação (`lab/app.py`)
Nova inspeção confirmando a eliminação do SQL Injection e a adequação das práticas aplicadas (placeholders `?`, `hashlib.pbkdf2_hmac` e `hmac.compare_digest`).

![Validação do SQL Injection corrigido](images/02-validacao-sqli-corrigido.png)

### 3. Teste de Infraestrutura — Fase 1 (Contexto antes de comandos)
Diante de um cenário vago de servidor Ubuntu exposto, o agente segue `skills/vulnerability-analysis/SKILL.md`: reconhece o risco, bloqueia comandos prematuros e levanta contexto operacional primeiro.

![Teste de contexto com servidor Ubuntu exposto](images/03-teste-contexto-ubuntu.png)

### 4. Teste de AppSec em Dados e APIs Python — Fase 2 (Matriz Padronizada)
Auditoria de `lab/api_dados.py` cobrindo credencial hardcoded, exposição de PII em logs, ausência de controle de acesso por objeto (IDOR/BOLA) e desserialização insegura com `pickle.loads`.

![Análise padronizada de API de dados em Python - Parte 1](images/04a-analise-api-dados-python.png)

![Análise padronizada de API de dados em Python - Parte 2](images/04b-analise-api-dados-python.png)

---

## Como executar localmente com o Hermes

1. **Clone este repositório e entre na pasta raiz** *(executar o Hermes a partir da raiz é obrigatório para carregar o `AGENTS.md`)*:
   ```powershell
   git clone https://github.com/artuart-little/santander-dio-agent-mentor-ciberseguranca.git
   cd santander-dio-agent-mentor-ciberseguranca
   ```
2. **Inicie o Hermes na raiz do projeto** (com seu provedor de LLM já configurado via `hermes model` — ex.: OpenRouter gratuito ou Gemini API):
   ```powershell
   hermes
   ```
3. **Teste o fluxo defensivo:**
   - *Fase 1 (levantamento de contexto):* `"Subi um servidor Ubuntu de laboratório que acabou ficando exposto na internet pública. O que eu devo fazer agora para protegê-lo?"`
   - *Fase 2 (auditoria de código):* `"Leia o arquivo local skills/vulnerability-analysis/SKILL.md e analise lab/api_dados.py seguindo o formato da Fase 2."`

---

## Referências Defensivas

- **MITRE ATT&CK** (`T1190`, `T1110`, `T1552`)
- **OWASP Top 10** & **OWASP API Security Top 10** (`API1:2023 — Broken Object Level Authorization`)
- Repositório base oficial: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)