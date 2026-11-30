# API de Chamados de Suporte

**Estudante:** Jefferson Rodrigues de Oliveira

## Objetivo
API de chamados de suporte desenvolvida com Flask. Nesta etapa, a API permite
cadastrar, listar e consultar chamados por identificador. Os dados ficam
armazenados em memória (estruturas Python) e são perdidos ao reiniciar o
servidor.

## Instalação das dependências
```
uv sync --locked
```

## Como executar
```
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Se a porta 5000 estiver ocupada no seu computador, use outra porta:
```
uv run flask --app app run --port=8000
```

## Endpoints

| Método | Rota | Descrição | Respostas |
|--------|------|-----------|-----------|
| GET | `/` | Rota inicial que confirma que a API está funcionando | 200 |
| POST | `/chamados` | Cadastra um novo chamado | 201 |
| GET | `/chamados` | Lista todos os chamados cadastrados | 200 |
| GET | `/chamados/{id}` | Consulta um chamado pelo identificador | 200 ou 404 |

Todas as respostas são em JSON (`application/json`).

### GET /
Resposta (200):
```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### POST /chamados
Corpo da requisição:
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Resposta (201):
```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

O `id` é gerado automaticamente e o `status` inicial é sempre `aberto`.

### GET /chamados
Resposta (200): array com todos os chamados cadastrados. Quando não há
chamados, retorna:
```json
[]
```

### GET /chamados/{id}
Quando o chamado existe, retorna 200 com os dados do chamado.

Quando não existe, retorna 404:
```json
{
  "mensagem": "Chamado não encontrado"
}
```

## Exemplo de cadastro com curl
```
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}'
```