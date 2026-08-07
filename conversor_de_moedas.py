cotacoes = {
    1: 1.0,
    2: 5.40,
    3: 6.30,
    4: 7.20
}
while True:
    print("moedas :")
    print("1 = real")
    print("2 = dolar")
    print("3 = euro")
    print("4 = libra")
    origem= int(input("qual moeda deseja converter ?"))
    quanto= int(input("quanto deseja converter ?"))
    
    destino= int(input("Para qual ?"))

    valor_reais = quanto * cotacoes[origem]

    if destino == 1:
        print(valor_reais)

    elif destino == 2:
        d= valor_reais / 5.40
        print(d)

    elif destino == 3:
            d= valor_reais / 6.30
            print(d)

    elif destino == 4:
            d= valor_reais / 7.20
            print(d)

    
        

    




