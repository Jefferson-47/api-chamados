# Testes manuais do CRUD

Estudante: Jefferson Rodrigues de Oliveira

Testes feitos pela Swagger UI (http://localhost:8000/apidocs/), na ordem do roteiro, com o servidor recém-iniciado e sem mexer no código durante a sequência.

| # | Operação | Esperado | Observado | Resultado |
|---|----------|----------|-----------|-----------|
| 1 | GET /chamados (sem registros) | 200 e `[]` | 200 e `[]` | Sucesso |
| 2 | POST /chamados (dois chamados) | 201 nos dois, IDs diferentes, status `aberto` | 201 nos dois, IDs 1 e 2, status `aberto` | Sucesso |
| 3 | GET /chamados | Os dois chamados | 200 com os chamados 1 e 2 | Sucesso |
| 4 | GET /chamados/1 e GET /chamados/2 | 200 e os dados de cada um | 200 nos dois, dados corretos | Sucesso |
| 5 | PUT /chamados/1 | 200, mesmo ID, campos atualizados | 200, ID 1, campos atualizados | Sucesso |
| 6 | GET /chamados/1 e GET /chamados/2 | Primeiro atualizado, segundo igual | 200 nos dois: o 1 atualizado, o 2 sem mudança | Sucesso |
| 7 | DELETE /chamados/1 | 204 sem corpo | 204 sem corpo | Sucesso |
| 8 | GET /chamados/1 (excluído) | 404 e mensagem JSON | 404 com `{"mensagem": "Chamado não encontrado"}` | Sucesso |
| 9 | GET /chamados | Só o segundo chamado | 200 só com o chamado 2 | Sucesso |
| 10 | PUT e DELETE /chamados/999 | 404 nas duas, sem alterar nada | 404 nas duas, lista continuou só com o chamado 2 | Sucesso |

## JSON enviado

Cadastro 1 (POST /chamados), retornou ID 1:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Cadastro 2 (POST /chamados), retornou ID 2:

```json
{
  "titulo": "Computador não liga",
  "descricao": "O computador da secretaria não inicia.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```

Atualização do chamado 1 (PUT /chamados/1):

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora foi reconectada à rede do laboratório.",
  "solicitante": "Ana",
  "status": "em andamento",
  "prioridade": "alta"
}
```

Atualização com ID inexistente (PUT /chamados/999):

```json
{
  "titulo": "Chamado inexistente",
  "descricao": "Tentativa de atualizar um id que não existe.",
  "solicitante": "Teste",
  "status": "fechado",
  "prioridade": "baixa"
}
```

Nenhuma falha encontrada, então não precisei corrigir o código.