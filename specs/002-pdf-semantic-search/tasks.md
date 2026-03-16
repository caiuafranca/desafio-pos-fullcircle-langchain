# Tasks: Ingestao e Busca Semantica em PDF

**Input**: Design documents from `/specs/002-pdf-semantic-search/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Testes automatizados nao foram explicitamente exigidos na especificacao; esta lista foca implementacao e validacao funcional manual via quickstart.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Single project: `src/`, `tests/` at repository root
- Documentation da feature: `specs/002-pdf-semantic-search/`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Inicializacao do projeto para suportar ingestao e consulta CLI

- [ ] T001 Criar arquivo de dependencias em `requirements.txt`
- [ ] T002 [P] Criar template de variaveis de ambiente em `.env.example`
- [ ] T003 [P] Criar configuracao de banco vetorial em `docker-compose.yml`
- [ ] T004 Criar estrutura base dos scripts em `src/ingest.py`, `src/search.py` e `src/chat.py`
- [ ] T005 Atualizar guia de execucao em `README.md` com fluxo Docker Compose + CLI

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Infraestrutura de aplicacao compartilhada que bloqueia as historias

**Critical**: Nenhuma historia deve iniciar antes desta fase

- [ ] T006 Implementar carregamento centralizado de configuracao em `src/config.py`
- [ ] T007 [P] Implementar fabrica de conexao vetorial em `src/vector_store.py`
- [ ] T008 [P] Implementar loader e segmentacao de PDF em `src/pdf_pipeline.py`
- [ ] T009 Implementar selecao de provedores e clientes de embeddings/LLM em `src/providers.py`
- [ ] T010 Implementar utilitarios de logging e tratamento de erro em `src/logging_utils.py`
- [ ] T011 Implementar utilitarios de montagem de prompt com regra de fallback em `src/prompt_builder.py`

**Checkpoint**: Fundacao pronta para iniciar historias de usuario

---

## Phase 3: User Story 1 - Ingerir documento para base de conhecimento (Priority: P1) MVP

**Goal**: Permitir ingestao completa de PDF em base vetorial com metadados

**Independent Test**: Executar `python src/ingest.py` com `document.pdf` valido e confirmar persistencia dos trechos e metadados

### Implementation for User Story 1

- [ ] T012 [P] [US1] Implementar modelo de documento e status de ingestao em `src/models/documento_fonte.py`
- [ ] T013 [P] [US1] Implementar modelo de trecho de conhecimento em `src/models/trecho_conhecimento.py`
- [ ] T014 [US1] Implementar servico de ingestao com fluxo extrair-segmentar-vetorizar-persistir em `src/services/ingestion_service.py`
- [ ] T015 [US1] Implementar comando principal de ingestao em `src/ingest.py`
- [ ] T016 [US1] Adicionar validacoes de entrada e mensagens de falha de ingestao em `src/ingest.py`
- [ ] T017 [US1] Atualizar quickstart com verificacao de ingestao concluida em `specs/002-pdf-semantic-search/quickstart.md`

**Checkpoint**: User Story 1 funcional e validada isoladamente

---

## Phase 4: User Story 2 - Fazer perguntas e receber respostas com base no documento (Priority: P2)

**Goal**: Permitir consulta unica e chat CLI com resposta fundamentada no contexto recuperado

**Independent Test**: Executar `python src/search.py "<pergunta contextual>"` e `python src/chat.py`, validando resposta aderente aos trechos recuperados

### Implementation for User Story 2

- [ ] T018 [P] [US2] Implementar modelo de consulta de usuario em `src/models/consulta_usuario.py`
- [ ] T019 [P] [US2] Implementar modelo de resposta assistida em `src/models/resposta_assistida.py`
- [ ] T020 [US2] Implementar servico de recuperacao semantica top-k em `src/services/retrieval_service.py`
- [ ] T021 [US2] Implementar servico de resposta com grounding estrito em `src/services/answer_service.py`
- [ ] T022 [US2] Implementar comando de busca unica por argumento em `src/search.py`
- [ ] T023 [US2] Implementar loop interativo de chat no terminal em `src/chat.py`
- [ ] T024 [US2] Registrar evidencias (chunk ids) no fluxo de resposta em `src/services/answer_service.py`

**Checkpoint**: User Stories 1 e 2 funcionais de forma independente

---

## Phase 5: User Story 3 - Garantir comportamento confiavel para perguntas fora de contexto (Priority: P3)

**Goal**: Garantir fallback literal e bloqueio de respostas sem evidencia

**Independent Test**: Executar perguntas fora do contexto e confirmar retorno literal da mensagem padrao em search/chat

### Implementation for User Story 3

- [ ] T025 [US3] Implementar validacao de evidencia explicita antes de responder em `src/services/answer_service.py`
- [ ] T026 [US3] Implementar retorno literal obrigatorio de fallback em `src/prompt_builder.py`
- [ ] T027 [US3] Implementar tratamento de pergunta vazia no CLI em `src/search.py` e `src/chat.py`
- [ ] T028 [US3] Implementar mensagens padronizadas para base sem dados em `src/services/retrieval_service.py`
- [ ] T029 [US3] Atualizar contrato de CLI com regras de fora de contexto em `specs/002-pdf-semantic-search/contracts/cli-interface.md`

**Checkpoint**: Todas as historias funcionais e comportamento anti-alucinacao aplicado

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Consolidacao final da entrega

- [ ] T030 [P] Revisar documentacao operacional final em `README.md` e `docs/requisitos.md`
- [ ] T031 [P] Ajustar consistencia entre `specs/002-pdf-semantic-search/spec.md`, `plan.md` e `quickstart.md`
- [ ] T032 Executar validacao ponta a ponta do quickstart e registrar ajustes em `specs/002-pdf-semantic-search/quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- Phase 1 (Setup): sem dependencias
- Phase 2 (Foundational): depende da conclusao da Phase 1 e bloqueia historias
- Phase 3 (US1): depende da conclusao da Phase 2
- Phase 4 (US2): depende da conclusao da Phase 2 e da persistencia de dados da US1 para validacao completa
- Phase 5 (US3): depende da conclusao da Phase 4
- Phase 6 (Polish): depende das historias alvo concluidas

### User Story Dependencies

- US1 (P1): inicia apos fundacao, sem dependencia de outras historias
- US2 (P2): requer fundacao e base vetorial populada para validacao real
- US3 (P3): depende do fluxo de resposta da US2 para aplicar regras de fallback

### Parallel Opportunities

- Setup: T002 e T003 podem executar em paralelo
- Foundational: T007 e T008 podem executar em paralelo
- US1: T012 e T013 podem executar em paralelo
- US2: T018 e T019 podem executar em paralelo
- Polish: T030 e T031 podem executar em paralelo

---

## Parallel Example: User Story 1

```bash
Task: "T012 [US1] Implementar modelo de documento em src/models/documento_fonte.py"
Task: "T013 [US1] Implementar modelo de trecho em src/models/trecho_conhecimento.py"
```

## Parallel Example: User Story 2

```bash
Task: "T018 [US2] Implementar modelo de consulta em src/models/consulta_usuario.py"
Task: "T019 [US2] Implementar modelo de resposta em src/models/resposta_assistida.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Concluir Phase 1 (Setup)
2. Concluir Phase 2 (Foundational)
3. Concluir Phase 3 (US1)
4. Validar ingestao isoladamente com `python src/ingest.py`

### Incremental Delivery

1. Entregar MVP de ingestao (US1)
2. Entregar consulta contextual (US2)
3. Entregar reforco anti-alucinacao e fallback estrito (US3)
4. Finalizar documentacao e validacao ponta a ponta (Polish)

### Parallel Team Strategy

1. Time conclui Setup + Foundational
2. Dev A foca US1 enquanto Dev B prepara modelos de US2
3. Integrar US2 e US3 apos fundacao consolidada

---

## Notes

- Todos os itens seguem formato de checklist com ID sequencial e caminho de arquivo
- Tarefas com `[P]` foram marcadas apenas quando nao compartilham dependencia imediata
- Escopo MVP sugerido: concluir ate T017 (US1)
