# Research - Ingestao e Busca Semantica em PDF

## Decision 1: Estrategia de segmentacao do documento
- Decision: Usar segmentacao por caracteres com tamanho 1000 e sobreposicao 150.
- Rationale: Atende requisito funcional e preserva contexto entre blocos adjacentes, reduzindo perda semantica em fronteiras.
- Alternatives considered:
  - Segmentacao sem overlap: descartada por maior risco de perda de contexto.
  - Segmentacao por pagina inteira: descartada por granularidade baixa para recuperacao.

## Decision 2: Modelo de armazenamento vetorial
- Decision: Persistir blocos e embeddings em PostgreSQL com extensao vetorial, incluindo metadados de origem e posicao.
- Rationale: Atende requisito de armazenamento, facilita consulta semantica e auditoria dos trechos retornados.
- Alternatives considered:
  - Vetor em memoria: descartado por nao persistir entre execucoes.
  - Banco vetorial externo dedicado: descartado por aumentar custo de operacao para escopo educacional.

## Decision 3: Politica de recuperacao
- Decision: Recuperar os 10 trechos mais relevantes para cada pergunta.
- Rationale: Alinha com requisito de consulta e melhora cobertura do contexto para respostas fundamentadas.
- Alternatives considered:
  - k menor (3-5): descartado por risco de contexto insuficiente.
  - k maior (20+): descartado por aumentar latencia sem ganho proporcional para um unico PDF.

## Decision 4: Regra de resposta fora de contexto
- Decision: Forcar resposta literal "Nao tenho informacoes necessarias para responder sua pergunta." quando nao houver evidencia explicita.
- Rationale: Cumpre requisitos de nao-alucinacao e padroniza validacao funcional.
- Alternatives considered:
  - Mensagens de fallback variaveis: descartadas por dificultar testes e previsibilidade.
  - Resposta interpretativa parcial: descartada por violar restricao de grounding estrito.

## Decision 5: Estrategia de provedores de IA
- Decision: Definir configuracao por ambiente para embeddings e geracao com suporte a OpenAI e Gemini.
- Rationale: Mantem flexibilidade sem alterar fluxo funcional, preservando compatibilidade com requisitos do projeto.
- Alternatives considered:
  - Provedor unico fixo: descartado por reduzir portabilidade.
  - Selecao dinamica por pergunta: descartada por complexidade desnecessaria neste escopo.

## Decision 6: Observabilidade e tratamento de falhas
- Decision: Padronizar logs de processo (ingestao, consulta, erros) e mensagens claras ao usuario no CLI.
- Rationale: Suporta diagnostico rapido sem expor segredos e melhora experiencia operacional.
- Alternatives considered:
  - Silenciar erros tecnicos: descartado por dificultar suporte.
  - Exibir stacktrace completo ao usuario final: descartado por risco de exposicao de detalhes sensiveis.

## Decision 7: Estrategia de testes
- Decision: Combinar testes unitarios para funcoes de transformacao/prompt e testes de integracao para ingestao e consulta CLI.
- Rationale: Cobre regras centrais de negocio e reduz risco de regressao no fluxo ponta a ponta.
- Alternatives considered:
  - Apenas testes manuais: descartado por baixa repetibilidade.
  - Apenas testes de integracao: descartado por diagnostico mais dificil de falhas finas.
