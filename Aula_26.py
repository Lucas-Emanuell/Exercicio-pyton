pessoas = [
   { "nome": "Lucas",
    "idade": 20,
    "profição": "Desenvolvedor"},

    {"nome": "Felipe",
    "idade": 21,
    "profição": "Artista"}
    ]
nome = input("Nome: ")
idade = input("Idade: ")
profissao = input("Profissão: ")

pessoas.append({
    "nome": nome,
    "idade": idade,
    "profissao": profissao
})

print(pessoas)
