# Desafio POS - FullCycle LangChain

Projeto CLI para ingestao de PDF em base vetorial e consulta semantica com resposta restrita ao contexto recuperado.

## Requisitos
- Python 3.11+
- Docker + Docker Compose
- Chave de provedor LLM/embeddings (padrao OpenAI)

## Setup rapido
1. Copie `.env.example` para `.env` e preencha as credenciais.
2. Suba o banco vetorial:
   - `docker compose up -d`
3. Instale dependencias:
   - `pip install -r requirements.txt`

## Uso
- Ingestao:
  - `python src/ingest.py`
- Busca unica:
  - `python src/search.py "Sua pergunta"`
- Chat:
  - `python src/chat.py`

## Regras de resposta
- O sistema responde somente com contexto recuperado da base.
- Sem evidencia explicita, a resposta e literal:
  - `Nao tenho informacoes necessarias para responder sua pergunta.`
