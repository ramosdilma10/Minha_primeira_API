from flask import Flask,jsonify,request

app = Flask(__name__)   # modelo padrao(estou criando um arquivo com um objeto flask)
# Criando alunos
alunos = [
    {"id": 1, "nome": "Ana", "curso": "Tecnico em Informatica"},
    {"id": 2, "nome": "Bruno", "curso": "Tecnico em Desenvolvimento"},
    {"id": 3, "nome": "Carla", "curso": "Tecnico em Informatica"}
]
### Criando tarefas para id (1 e 2)
tarefas = [
    { 'id': 1,
      'titulo': 'Estudar Flash',
      'descricao': 'Criar minha primeira API',
      'concluida': False
      },
    { 'id': 2,
      'titulo': 'Fazer Exercicios',
      'descricao': 'Praticar endpoints da API',
      'concluida': False
      },
    { 'id': 3,
      'titulo': 'Exercicios',
      'descricao': 'Exercicios de API',
      'concluida': False
    }
]

@app.route('/')
def home():
    return jsonify({
        "message": "Minha primeira API esta funcionando",
        "status": "ok"
                    })



##Metodo GET
@app.route("/health",methods=['GET'])
def health():
    return jsonify({
        "status": "ok",
        "message": "Minha primeira API esta saudavel e funcionando"
    })

##Metodo GET

@app.route("/alunos", methods=['GET'])
def listar_alunos():
    return jsonify(alunos)

# vamos criar uma rota que vai buscar o aluno pelo seu ID
@app.route("/alunos/<int:id>")
def buscar_aluno(id):
    for aluno in alunos:
        if aluno["id"] == id:
            return jsonify(aluno)
    return jsonify({"erro": "Aluno nao encontrado"}),404


###Metodo GET
@app.route("/tarefas", methods=['GET'])
def listar_tarefas():
    return jsonify(tarefas)

@app.route("/tarefas/<int:id>", methods=['GET'])
def buscar_tarefa(id):
    for tarefa in tarefas:
        if tarefa["id"] == id:
            return jsonify(tarefa)


###Metodo POST
@app.route("/tarefas", methods=['POSt'])
def criar_tarefa():
    dados = request.get_json()

    if not(dados):
        return jsonify({"erro" : "Nenhum dado foi enviado"}),400

    if"titulo" not in dados or "descricao" not in dados:
        return jsonify({"erro":"Os campos 'titulo' e 'descricao' sao obrigatorio"}),400

    nova_tarefa={
        'id':len(tarefas)+1,
        'titulo': dados['titulo'],
        'descricao':dados['descricao'],
        'concluida':False
    }

    tarefas.append(nova_tarefa)
    return jsonify(nova_tarefa), 201


##Metodo PUT
@app.route("/tarefas/<int:id>", methods=['PUt'])
def atualizar_tarefa(id):
    dados = request.get_json()

    campos_obrigatorios = ['titulo', 'descricao', 'concluida']

    for campo in campos_obrigatorios:
        if campo not in dados:
            return jsonify({"erro" : f"Campo {campo} eobrigatorio"}),400

    for tarefa in tarefas:
        if tarefa ["id"] == id:
            tarefa ["titulo"] = dados["titulo"]
            tarefa ["descricao"] = dados["descricao"]
            tarefa ["concluida"] = dados["concluida"]

            return jsonify(tarefa), 201

    return jsonify({"erro" : "nao encontrado"}),404



#Metodo PATCH
@app.route("/tarefas/<int:id>", methods=['PATCH'])
def atualizar_tarefa_PATCH(id):
    dados_tarefas = request.get_json()

    for tarefa in tarefas:
        if tarefa ["id"] == id:
            if"titulo" not in dados_tarefas:
                tarefa["titulo"] = dados_tarefas["titulo"]

            if"descricao" not in dados_tarefas:
                tarefa["descricao"] = dados_tarefas["descricao"]

            if"concluida" not in dados_tarefas:
                tarefa["concluida"] = dados_tarefas["concluida"]

            return jsonify(tarefa), 201

    return jsonify({"erro" : "ID tarefa nao encontrado"}),404



#PATCH SEGUNDA OPCAO
@app.route("/tarefas/<int:id>", methods=['PATCH'])
def atualizar_campo_tarefa(id):
    dados_tarefas = request.get_json()
    for tarefa in tarefas:
        if tarefa ["id"] == id:
            tarefa["titulo"] = dados_tarefas.get("titulo", tarefa["titulo"])
            tarefa["descricao"] = dados_tarefas.get("descricao", tarefa["descricao"])
            tarefa["concluida"] = dados_tarefas.get("concluida", tarefa["concluida"])

            return jsonify(tarefa), 201

    return jsonify({"erro": "nao encontrado"}), 404


# DELETE
@app.route("/tarefas/<int:id>", methods=['DELETE'])
def excluir_campo_tarefa(id):
    for tarefa in tarefas:
        if tarefa ["id"] == id:
            tarefas.remove(tarefa)
            return jsonify({"mensagem": "Tarefa removida com sucesso"}), 201

    return jsonify({"erro": "ID tarefa nao encontrado"}), 404



                        ####ALUNOS

## Metodo POST
@app.route("/alunos", methods=['POST'])
def criar_alunos():
    dados = request.get_json()

    if not(dados):
        return jsonify({"erro" : "Nenhum dado foi enviado"}),400

    if"nome" not in dados or "curso" not in dados:
        return jsonify({"erro":"Os campos 'nome' e 'curso' sao obrigatorio"}),400

    novo_aluno = {
        "id": len(alunos)+ 1,
        "nome": dados['nome'],
        "curso": dados['curso']
    }

    alunos.append(novo_aluno)
    return jsonify(novo_aluno), 201


### Metodo PUT
@app.route("/alunos/<int:id>", methods=['PUT'])
def atualizar_aluno(id):
    dados_alunos = request.get_json()

    campos_obrigatorios_alunos = ['nome', 'curso']

    for campo in campos_obrigatorios_alunos:
        if campo not in dados_alunos:
            return jsonify({"erro" : f"Campo {campo} e obrigatorio"}),400

    for aluno in alunos:
        if aluno ["id"] == id:
            aluno ["nome"] = dados_alunos["nome"]
            aluno ["curso"] = dados_alunos["curso"]

            return jsonify(aluno), 201

    return jsonify({"erro" : "Id aluno nao encontrado"}),404


### Metodo PATCH -> opcao mais simples

@app.route("/alunos/<int:id>", methods=['PATCH'])
def atualizar_campo_aluno(id):
    dados_alunos = request.get_json()
    for aluno in alunos:
        if aluno ["id"] == id:
            aluno["nome"] = dados_alunos.get("nome", aluno["nome"])
            aluno["curso"] = dados_alunos.get("curso", aluno["curso"])


            return jsonify(aluno), 201

    return jsonify({"erro": "ID aluno nao encontrado"}), 404


##Metodo DELETE
@app.route("/alunos/<int:id>", methods=['DELETE'])
def excluir_campo_aluno(id):
    for aluno in alunos:
        if aluno ["id"] == id:
            alunos.remove(aluno)
            alunos.remove(aluno["nome"])
            return jsonify({"mensagem": "Aluno removido com sucesso"}), 201

    return jsonify({"erro": "ID aluno nao encontrado"}), 404



if __name__ == '__main__':    # modelo padrao
    app.run(debug=True)