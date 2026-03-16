# CLI Interface Contract

## Purpose
Definir o contrato funcional dos scripts de ingestao, busca e chat para garantir comportamento consistente e testavel.

## Command: `python src/ingest.py`

### Input Contract
- Entrada principal: arquivo `document.pdf` no diretorio raiz (ou caminho configurado por ambiente).
- Dependencias obrigatorias ativas: banco vetorial disponivel e credenciais do provedor configuradas.

### Output Contract
- Em sucesso: mensagem objetiva confirmando documento processado e quantidade de trechos gravados.
- Em erro: mensagem clara indicando etapa da falha (leitura, vetorizacao ou persistencia).

### Behavioral Guarantees
- Deve processar o documento completo em blocos configurados.
- Deve persistir metadados minimos por trecho.
- Nao deve registrar dados inconsistentes em caso de falha.

## Command: `python src/search.py "<pergunta>"`

### Input Contract
- Argumento posicional obrigatorio: texto da pergunta.
- Perguntas vazias devem ser rejeitadas com mensagem de uso.

### Output Contract
- Em sucesso contextual: resposta objetiva baseada apenas no contexto recuperado.
- Em ausencia de evidencia: retorno literal `Nao tenho informacoes necessarias para responder sua pergunta.`
- Em erro operacional: mensagem de erro sem dados sensiveis.

### Behavioral Guarantees
- Deve recuperar `k=10` trechos mais relevantes antes de gerar resposta.
- Deve impedir uso de conhecimento externo ao contexto recuperado.

## Command: `python src/chat.py`

### Input Contract
- Sessao interativa de terminal para perguntas sucessivas.
- Comando de saida definido em help inicial (ex.: `sair`, `exit` ou interrupcao manual).

### Output Contract
- Prompt inicial orientando usuario a digitar a pergunta.
- Uma resposta por pergunta seguindo as regras de grounding.
- Mensagem de encerramento ao finalizar sessao.

### Behavioral Guarantees
- Cada pergunta deve seguir o mesmo fluxo de recuperacao e resposta do `search.py`.
- O fallback deve ser literal quando nao houver evidencia.
