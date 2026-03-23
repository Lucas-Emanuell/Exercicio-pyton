saldo = 1000
print("1- Menu:\n2- Depositar\n3-Sacar\n4-Ver saldo\n5-Sair")


while True:
 Ato=int(input("oque deseja fazer ?"))
 if Ato ==2:
  Depo=int(input("Quanto ?   "))
  saldo = Depo+saldo
 elif Ato == 3:
   sacar =int(input("quanto ?  "))
   saldo = saldo - sacar
 elif Ato ==4:
  print("saldo: " + saldo)
 elif Ato==5:
  break

