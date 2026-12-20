# GuardAI — Especialização para Análise de Vulnerabilidades

Adaptei o DIO Agent para revisão de segurança em código e configurações, com foco em perguntar o contexto antes de sugerir correções.

## Por que essa especialização
Em revisões rápidas, respostas genéricas costumam ignorar se o código está exposto ou protegido. Quis fixar um roteiro de triagem (contexto, impacto, probabilidade, severidade e validação).

## O que eu criei ou alterei
- `skills/vulnerability-analysis/SKILL.md` e `README.md`: fluxo de análise sem atalho.
- `agent/knowledge/security-basics.md`: conceitos base e tríade CID.
- `agent/persona.md`: ajuste de postura para priorizar perguntas de contexto.
- `AGENTS.md`: registro da skill na tabela.
- `lab/app.py`: exemplo local com SQL Injection no login e versão parametrizada.

## Como rodar no Hermes
Abro o terminal dentro da pasta do projeto (se abrir fora, ele não acha os arquivos) e executo o Hermes conforme a documentação do repositório base. Peço a revisão de `lab/app.py` e, depois da troca para consulta parametrizada, peço uma nova leitura.

## Melhoria escolhida
Padronizei a saída em **impacto, probabilidade e severidade** para comparar achados simples no laboratório.
