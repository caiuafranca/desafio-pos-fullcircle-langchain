# Data Model - Ingestao e Busca Semantica em PDF

## Entity: DocumentoFonte

### Description
Representa o arquivo PDF submetido para ingestao e seu ciclo de processamento.

### Fields
- `document_id` (string, required): identificador unico do documento.
- `file_name` (string, required): nome do arquivo PDF.
- `file_path` (string, required): caminho do arquivo no projeto.
- `status` (enum, required): `pending`, `processing`, `completed`, `failed`.
- `processed_at` (datetime, optional): data/hora de conclusao da ingestao.
- `error_message` (string, optional): motivo da falha quando `status=failed`.

### Validation Rules
- `file_name` deve terminar em `.pdf`.
- `status=completed` exige `processed_at` preenchido.
- `status=failed` exige `error_message` preenchido.

### State Transitions
- `pending -> processing` ao iniciar ingestao.
- `processing -> completed` ao finalizar persistencia dos trechos.
- `processing -> failed` em erro de leitura, embedding ou escrita.

## Entity: TrechoConhecimento

### Description
Representa cada segmento textual do documento com embedding e metadados de origem.

### Fields
- `chunk_id` (string, required): identificador unico do trecho.
- `document_id` (string, required): referencia ao DocumentoFonte.
- `chunk_index` (integer, required): indice sequencial do trecho.
- `content` (string, required): texto do trecho.
- `content_length` (integer, required): tamanho do trecho em caracteres.
- `embedding` (vector, required): representacao vetorial do trecho.
- `page_number` (integer, optional): pagina original do PDF.
- `created_at` (datetime, required): data/hora da gravacao.

### Validation Rules
- `content` nao pode ser vazio.
- `content_length` deve ser maior que zero.
- `chunk_index` deve ser unico por `document_id`.
- `embedding` deve ter dimensao consistente com o modelo configurado.

### Relationships
- Muitos `TrechoConhecimento` pertencem a um `DocumentoFonte`.

## Entity: ConsultaUsuario

### Description
Representa uma pergunta recebida pelo CLI e os parametros de busca aplicados.

### Fields
- `query_id` (string, required): identificador unico da consulta.
- `query_text` (string, required): pergunta enviada no terminal.
- `asked_at` (datetime, required): data/hora da pergunta.
- `top_k` (integer, required): quantidade de trechos recuperados (esperado: 10).
- `document_scope` (string, optional): identificador logico do documento consultado.

### Validation Rules
- `query_text` deve conter ao menos um caractere nao branco.
- `top_k` deve ser inteiro positivo.

## Entity: RespostaAssistida

### Description
Representa a resposta retornada ao usuario e sua classificacao de grounding.

### Fields
- `response_id` (string, required): identificador unico da resposta.
- `query_id` (string, required): referencia a ConsultaUsuario.
- `response_text` (string, required): texto final enviado ao usuario.
- `response_type` (enum, required): `contextual` ou `fallback`.
- `evidence_chunk_ids` (list[string], optional): ids dos trechos usados como evidencia.
- `answered_at` (datetime, required): data/hora da resposta.

### Validation Rules
- `response_type=fallback` exige `response_text` igual a mensagem padrao definida.
- `response_type=contextual` exige ao menos um item em `evidence_chunk_ids`.

### Relationships
- Uma `ConsultaUsuario` gera uma `RespostaAssistida`.
