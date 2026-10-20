
while True :    
    a =0 
    
    peso1= [10,9,8,7,6,5,4,3,2]
    nove_cpf = []
    cpf = input("Digite seu CPF: ")
    cpf = cpf.replace(".", "")
    cpf = cpf.replace("-", "")
    ultimo = cpf[-1]
    penultimo = cpf[-2]
  # verificando se tem 11 numeros
    for i in cpf:
        a += 1

    if a==11:
        #tirando os 9 primeiros numeros
        nove_cpf=cpf[0:9]
        
        #validando
        for i in range(9):
            numero = int(nove_cpf[i])
            peso = peso1[i]   
            soma =  (numero * peso) + soma

        divi = soma % 11
        if soma <= 1:
            if penultimo == 0:
               #segundo numero

            else :
                print("cpf invalido pois o 1º Dígito Verificador está errrado")     
        

    else:
        print("cpf inválido")

    
  