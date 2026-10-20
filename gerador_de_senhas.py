import random
import string
senha =[]

caracteres = string.ascii_uppercase + string.ascii_uppercase + string.punctuation + string.ascii_lowercase + string.digits

while True:
    print("Criador de senhas")
    tamanho=int(input("qual será o tamanho da sua senha ? "))

    for i in range(tamanho) :
        i = random.choice(caracteres)
        senha.append(i)

    print("".join(senha)) 

