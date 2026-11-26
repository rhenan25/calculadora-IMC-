import os
os.system("cls")

resposta = "sim"

while resposta == "sim":
    print("Seja Bem Vindo a Calculadora Índice de Massa Corporal")
    peso = float(input("Informe o seu peso:"))
    altura = float(input("Informe a sua altura:"))
    
    altura02 = altura * altura
    total = peso / altura02

    os.system("cls")

    print(f"O seu Índece de Massa Corporal(IMC) é:{total:.1f}")
    
    if total <= 18.5:
        print("Baixo peso")
    elif total >= 18.6 and total <= 24.9:
        print("Peso noraml")
    elif total >= 25.0 and total <= 29.9:
        print("Sobrepeso")
    elif total >= 30.0 and total <= 34.9:
        print("Obesidade grau 1")
    elif total >= 35.0 and total <= 39.9:
        print("Obesidade grau 2")
    elif total >= 40.0:
        print("Obesidade grau 3")

    input("Pressione Enter para encerrar...")
    os.system("cls")