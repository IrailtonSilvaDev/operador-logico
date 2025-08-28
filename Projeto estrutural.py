# Programa simples com operadores lógicos

idade = int(input("Digite sua idade: "))
tem_carteira = input("Você tem carteira de motorista? (s/n): ")

# Aqui vamos usar os operadores lógicos
if idade >= 18 and tem_carteira == "s":
    print("Você pode dirigir!")
elif idade >= 18 and tem_carteira == "n":
    print("Você é maior de idade, mas não pode dirigir sem carteira.")
elif idade < 18 or tem_carteira == "n":
    print("Você não pode dirigir.")
else:
    print("Condição não identificada.")
