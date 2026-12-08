from flasgger import Swagger
from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False

template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API para cadastrar, listar, consultar, atualizar e excluir chamados de suporte. Os dados ficam armazenados em memória.",
        "version": "1.0.0",
    },
    "tags": [
        {"name": "Geral", "description": "Rota inicial da API"},
        {"name": "Chamados", "description": "Operações de CRUD dos chamados"},
    ],
    "definitions": {
        "Chamado": {
            "type": "object",
            "properties": {
                "id": {"type": "integer", "example": 1},
                "titulo": {"type": "string", "example": "Impressora sem conexão"},
                "descricao": {
                    "type": "string",
                    "example": "A impressora do laboratório não aparece na rede.",
                },
                "solicitante": {"type": "string", "example": "Ana"},
                "prioridade": {"type": "string", "example": "media"},
                "status": {"type": "string", "example": "aberto"},
            },
        },
        "Mensagem": {
            "type": "object",
            "properties": {"mensagem": {"type": "string"}},
        },
    },
}

swagger = Swagger(app, template=template)

# Armazenamento em memória
chamados = []
proximo_id = 1


@app.get("/")
def inicio():
    """Verifica se a API está em funcionamento.
    ---
    tags:
      - Geral
    description: Rota inicial que confirma que a API de chamados está em funcionamento.
    produces:
      - application/json
    responses:
      200:
        description: API em funcionamento
        schema:
          $ref: '#/definitions/Mensagem'
        examples:
          application/json:
            mensagem: API de chamados em funcionamento
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def cadastrar_chamado():
    """Cadastra um novo chamado.
    ---
    tags:
      - Chamados
    description: Cria um chamado com id gerado automaticamente e status inicial aberto.
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado cadastrado com sucesso
        schema:
          $ref: '#/definitions/Chamado'
    """
    global proximo_id

    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados.append(chamado)
    proximo_id += 1

    return jsonify(chamado), 201


@app.get("/chamados")
def listar_chamados():
    """Lista todos os chamados.
    ---
    tags:
      - Chamados
    description: Retorna um array com todos os chamados cadastrados. Quando não há registros, retorna um array vazio.
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados, que pode estar vazia
        schema:
          type: array
          items:
            $ref: '#/definitions/Chamado'
    """
    return jsonify(chamados), 200


@app.get("/chamados/<int:chamado_id>")
def consultar_chamado(chamado_id):
    """Consulta um chamado pelo identificador.
    ---
    tags:
      - Chamados
    description: Retorna os dados do chamado correspondente ao id informado no caminho.
    produces:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      200:
        description: Chamado encontrado
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado
        schema:
          $ref: '#/definitions/Mensagem'
        examples:
          application/json:
            mensagem: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.put("/chamados/<int:chamado_id>")
def atualizar_chamado(chamado_id):
    """Atualiza um chamado existente.
    ---
    tags:
      - Chamados
    description: Atualiza os campos editáveis do chamado informado, preservando o id. Não cria novos chamados nem altera os demais.
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
      - name: body
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora foi reconectada à rede do laboratório.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado
        schema:
          $ref: '#/definitions/Mensagem'
        examples:
          application/json:
            mensagem: Chamado não encontrado
    """
    dados = request.get_json()

    for chamado in chamados:
        if chamado["id"] == chamado_id:
            chamado["titulo"] = dados["titulo"]
            chamado["descricao"] = dados["descricao"]
            chamado["solicitante"] = dados["solicitante"]
            chamado["status"] = dados["status"]
            chamado["prioridade"] = dados["prioridade"]
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.delete("/chamados/<int:chamado_id>")
def excluir_chamado(chamado_id):
    """Exclui um chamado.
    ---
    tags:
      - Chamados
    description: Remove o chamado correspondente ao id informado. Em caso de sucesso, não há corpo na resposta.
    produces:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      204:
        description: Chamado excluído com sucesso, sem corpo na resposta
      404:
        description: Chamado não encontrado
        schema:
          $ref: '#/definitions/Mensagem'
        examples:
          application/json:
            mensagem: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            chamados.remove(chamado)
            return "", 204

    return jsonify({"mensagem": "Chamado não encontrado"}), 404