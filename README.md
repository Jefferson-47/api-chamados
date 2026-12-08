# API de Chamados de Suporte

**Estudante:** Jefferson Rodrigues de Oliveira

## Sobre
API de chamados de suporte feita com Flask. Permite cadastrar, listar, consultar, atualizar e excluir chamados. Os dados ficam em memória, então são apagados quando o servidor reinicia. A documentação é feita com Flasgger (Swagger 2.0).

## Instalação das dependências
```
uv sync --locked
```

## Como executar
```
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Se a porta 5000 estiver ocupada no seu computador, use outra:
```
uv run flask --app app run --port=8000
```

Não use o modo debug com recarga automática, porque ao recarregar os dados em memória são perdidos.

## Documentação
Com o servidor rodando (trocando a porta se necessário):

- Swagger UI: http://localhost:5000/apidocs/
- Especificação JSON: http://localhost:5000/apispec_1.json

## Endpoints

| Método | Rota | Descrição | Respostas |
|--------|------|-----------|-----------|
| GET | `/` | Rota inicial, confirma que a API está funcionando | 200 |
| POST | `/chamados` | Cadastra um chamado | 201 |
| GET | `/chamados` | Lista todos os chamados | 200 |
| GET | `/chamados/{id}` | Consulta um chamado pelo ID | 200, 404 |
| PUT | `/chamados/{id}` | Atualiza um chamado | 200, 404 |
| DELETE | `/chamados/{id}` | Exclui um chamado | 204, 404 |

Quando o chamado não existe, a resposta é 404 com:
```json
{
  "mensagem": "Chamado não encontrado"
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

Resposta (201). O `id` é gerado pela API e o `status` começa como `aberto`:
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

### PUT /chamados/{id}
Recebe os cinco campos editáveis. O ID não muda.
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora foi reconectada à rede do laboratório.",
  "solicitante": "Ana",
  "status": "em andamento",
  "prioridade": "alta"
}
```

### DELETE /chamados/{id}
Retorna 204 sem corpo quando o chamado é excluído.

## Exemplo de cadastro com curl
```
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}'
```

## Testes
O registro dos testes manuais feitos pela Swagger UI está no arquivo [TESTES.md](TESTES.md).