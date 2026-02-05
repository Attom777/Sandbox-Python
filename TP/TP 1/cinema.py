menu = ["Acheter des places","Quitter"]
rep = 0
while type(rep) != int() and (int(rep) > len(menu) or int(rep) <= 0):
  print("---- BIENVENUE ----\n\n")
  for i in range(len(menu)):
    print("{}. {}".format((i+1), menu[i]))
  print("")
  rep = input("")

rep = int(rep)

if rep == 1:

  input("Continuer... ")
elif rep == 2:

  print("---- Merci Aurevoir ----\n")
  input("")


while True:
  name = input("QUEL EST VOTRE PRÉNOM ?\n\n")
  if name != "" and 11 >= len(name) >= 3:
    break
  else:

    print("3 caractères minimum et 11 maximum\n")
    input("Continuer... ")



old = int(input("Bonjour {} quel est votre age ?\n\n".format(name.upper())))

prix = [0,7]
promo = [0000,"CINE"]
promoo = 0

if old < 5:
  price = prix[0]
elif 50 > old >= 5:
  price = prix[1] 
elif old >= 50:
  price = prix[1]*(1-(25/100))


promo_input = input("Avez-vous un code promo ? (O/N)\n\n")
if promo_input == "O" or promo_input == "o":
  code_promo = input("Quel est le code promo ?")
  if code_promo == promo[0] or code_promo == promo[1]:
    promoo = price*0.8
  else:
    promoo = 0
elif promo_input == "N" or promo_input == "n":
  code_promo = 0
else: 
  print("error")

price = price + promoo
print(promoo)
print("Vous devez payer : {} $".format(price))
