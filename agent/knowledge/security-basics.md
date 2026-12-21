# Fundamentos de Cibersegurança e AppSec

Este arquivo fornece a base conceitual utilizada pelo **DIO Agent** durante mentorias de cibersegurança, revisões de código Python, APIs, bancos de dados e infraestrutura de laboratório.

---

## 1. Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada (ex.: consulta SQL montada por concatenação ou porta SSH aberta com senha fraca).
- **Ameaça:** evento ou agente com potencial de explorar uma vulnerabilidade e causar dano (ex.: varredura automatizada na internet tentando força bruta ou atacante enviando payload de SQL Injection).
- **Risco:** probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto desse evento sobre o ativo ou negócio.

> Sem vulnerabilidade explorável ou sem ameaça aplicável ao contexto, o risco muda drasticamente — por isso o levantamento de contexto sempre precede a correção.

---

## 2. Tríade CIA

Toda análise defensiva avalia quais pilares de segurança estão ameaçados:

- **Confidencialidade:** garantir que informações sejam acessadas apenas por pessoas ou serviços autorizados (ex.: evitar vazamento de senhas, chaves de API ou dados pessoais/PII em logs).
- **Integridade:** garantir que dados, modelos e códigos não sejam alterados ou corrompidos de forma indevida (ex.: impedir adulteração de registros via SQL Injection ou carga de arquivos manipulados).
- **Disponibilidade:** garantir que sistemas e dados permaneçam acessíveis quando necessários (ex.: prevenir indisponibilidade por abuso de APIs sem limite de taxa ou serviços expostos).

---

## 3. Matriz Padronizada de Risco (Impacto × Probabilidade)

Use esta referência para classificar a **Severidade** de maneira consistente e comparável entre casos:

| Impacto \ Probabilidade | Baixa | Média | Alta |
| :--- | :--- | :--- | :--- |
| **Crítico** | Alta | Crítica | Crítica |
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

### Critérios rápidos de classificação
- **Impacto Crítico:** comprometimento total de credenciais administrativas, vazamento em massa de PII/banco ou execução remota de código (RCE).
- **Impacto Alto:** acesso indevido a dados sensíveis de terceiros, elevação de privilégio ou interrupção de serviço relevante.
- **Impacto Médio:** exposição parcial de informações internas ou degradação limitada sem comprometimento completo.
- **Impacto Baixo:** falha de baixo efeito prático ou exposição restrita sem dados sensíveis.

---

## 4. Princípios Defensivos Essenciais

- **Menor Privilégio:** conceda a usuários, contas de banco, tokens e serviços apenas as permissões estritamente necessárias.
- **Defesa em Profundidade:** combine múltiplas camadas de proteção (rede, autenticação, validação de entrada, banco e logs) para que uma falha isolada não derrube tudo.
- **Superfície Mínima de Ataque:** desative portas, serviços, endpoints de debug e dependências desnecessárias.
- **Validação e Parametrização:** nunca confie diretamente em dados vindos de usuários, arquivos externos ou parâmetros HTTP.
- **Gestão Segura de Segredos:** mantenha senhas e chaves em variáveis de ambiente (`.env` fora do Git) ou cofres de segredos, nunca hardcoded no código.

---

## 5. Boas Práticas de AppSec para Dados, IA e APIs em Python

- **Bancos de dados e SQL:** use sempre consultas parametrizadas (`?`, `%s` com tupla de parâmetros ou ORM seguro) e contas de banco com permissão mínima.
- **Proteção de PII e Logs:** nunca registre senhas, tokens, CPFs, chaves ou payloads sensíveis em `print()`, arquivos de log ou respostas de erro HTTP.
- **Desserialização segura:** evite `pickle.loads()`, `eval()`, `exec()` e `yaml.load()` padrão em arquivos ou artefatos de modelos vindos de fontes externas; prefira formatos seguros como JSON, Parquet, Safetensors ou `yaml.safe_load()`.
- **Controle de acesso em APIs (OWASP API Security):** valide autenticação e autorização em nível de objeto (evitando IDOR/BOLA) antes de retornar registros por ID.
- **Segurança em ambientes de laboratório:** use exclusivamente dados fictícios, isole serviços em `127.0.0.1` quando não precisarem de rede externa e documente explicitamente quando um código é vulnerável para fins educacionais.

---

## 6. Frameworks de Referência Defensiva

- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas adversárias usada defensivamente para mapear vetores de ataque (ex.: `T1190 — Exploit Public-Facing Application`, `T1110 — Brute Force`, `T1552 — Unsecured Credentials`).
- **OWASP Top 10 / OWASP API Security Top 10:** catálogos de referência para priorizar correções em aplicações web e APIs (ex.: Injection, Broken Access Control, Security Misconfiguration).