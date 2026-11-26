import os
os.system("cls")

resposta = "sim"

while resposta == "sim":
    print("Seja Bem Vindo a Calculadora Índice de Massa Corporal")
    gordura = float(input("Informe o teu peso:"))
    altitude = float(input("Informe a tua altura:"))

    altitude02 = altitude * altitude
    total = gordura / altitude02

    print(f"Resultado: {total:.1f}")
    input("Pressione Enter para encerrar...")
    os.system("cls")