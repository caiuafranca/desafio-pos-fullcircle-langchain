# Quickstart - Ingestao e Busca Semantica em PDF

## 1. Pre-requisitos
- Python 3.11+
- Docker e Docker Compose
- Arquivo `.env` configurado com credenciais de provedor de IA
- Arquivo `document.pdf` disponivel na pasta `pdf` do projeto


## 2. Subir banco vetorial
```bash
docker compose up -d
```

## 3. Preparar ambiente Python
```bash
python -m venv venv
# Linux/macOS
source venv/bin/activate
# Windows PowerShell
venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## 4. Executar ingestao
```bash
python src/ingest.py
```

Resultado esperado:
- Documento processado em blocos.
- Blocos vetorizados e persistidos no banco vetorial.

## 5. Consultar por pergunta unica
```bash
python src/search.py "Qual o faturamento da Empresa SuperTechIABrazil?"
```

## 6. Iniciar chat interativo
```bash
python src/chat.py
```

Comportamento esperado:
- Perguntas com evidencia no documento retornam resposta contextual.
- Perguntas fora de contexto retornam: `Nao tenho informacoes necessarias para responder sua pergunta.`

## 7. Testes recomendados
```bash
pytest -q
```

Cobertura minima esperada:
- Segmentacao e validacao de perguntas.
- Regras de fallback literal.
- Fluxo de consulta com recuperacao top-k.
