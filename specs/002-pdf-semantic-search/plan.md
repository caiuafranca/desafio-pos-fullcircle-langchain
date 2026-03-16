# Implementation Plan: Ingestao e Busca Semantica em PDF

**Branch**: `002-pdf-semantic-search` | **Date**: 2026-03-03 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-pdf-semantic-search/spec.md`

## Summary

Entregar um fluxo CLI para ingestao de PDF em base vetorial e busca semantica com respostas estritamente fundamentadas no contexto recuperado, incluindo fallback literal para perguntas sem evidencia.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: LangChain, langchain-community, langchain-text-splitters, langchain-postgres, provedor de embeddings/LLM, python-dotenv
**Storage**: PostgreSQL com extensao vetorial
**Testing**: pytest (unit + integration)
**Target Platform**: Execucao local via terminal (Windows/Linux/macOS) com Docker
**Project Type**: CLI
**Performance Goals**: Responder em ate 10s em 95% das consultas de usuario unico
**Constraints**: Resposta estritamente baseada no contexto recuperado; fallback literal obrigatorio fora de contexto; top-k fixado em 10
**Scale/Scope**: Um documento principal por ingestao; uso educacional e demonstrativo

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Resultado pre-Phase 0: PASS COM RESSALVA
- Justificativa: `.specify/memory/constitution.md` esta em formato de template com placeholders e sem principios normativos efetivos para validacao objetiva.
- Acao aplicada: seguir governanca padrao do fluxo Speckit, mantendo rastreabilidade de decisoes em `research.md`, `data-model.md` e `contracts/`.
- Resultado pos-Phase 1: PASS COM RESSALVA (nenhuma contradicao detectada com regras explicitas, pois inexistentes)

## Project Structure

### Documentation (this feature)

```text
specs/002-pdf-semantic-search/
|-- plan.md
|-- research.md
|-- data-model.md
|-- quickstart.md
|-- contracts/
|   `-- cli-interface.md
`-- tasks.md
```

### Source Code (repository root)

```text
.
|-- docker-compose.yml
|-- requirements.txt
|-- .env.example
|-- document.pdf
|-- README.md
|-- src/
|   |-- ingest.py
|   |-- search.py
|   `-- chat.py
`-- tests/
    |-- unit/
    |-- integration/
    `-- contract/
```

**Structure Decision**: Projeto unico orientado a CLI, com scripts em `src/` e testes separados por tipo em `tests/`, alinhado ao escopo da feature e a estrutura obrigatoria descrita nos requisitos.

## Phase 0 - Research Outcomes

- Segmentacao definida em 1000 caracteres com overlap 150.
- Persistencia vetorial definida em PostgreSQL com metadados por trecho.
- Recuperacao definida com `k=10` por pergunta.
- Regra de fallback literal definida para ausencia de evidencia.
- Estrategia multi-provedor por configuracao de ambiente definida.
- Diretriz de logs e tratamento de falhas definida para suporte operacional.
- Estrategia de testes unitarios + integracao definida.

## Phase 1 - Design Outcomes

- Modelo de dados logico definido em `data-model.md` para DocumentoFonte, TrechoConhecimento, ConsultaUsuario e RespostaAssistida.
- Contrato de interface CLI definido em `contracts/cli-interface.md` para ingestao, busca pontual e chat interativo.
- Roteiro operacional de execucao e verificacao definido em `quickstart.md`.
- Contexto de agente atualizado via script de automacao.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Nenhuma | N/A | N/A |
