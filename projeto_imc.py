print("="*20)
print(" Calculadora IMC  ")
print("="*20)
while True:
    print(f"\nOlá, seja bem vindo a calculadora de IMC, escolha uma das opções abaixo!!")
    print('''[1] CALCULAR IMC
[2] O QUE É IMC?
[3] SAIR
    ''')
    try:
        opcao = int(input("Escolha uma das opções acima: "))

    except:
        print("Digite apenas números!")
        continue
    if opcao == 1:
        nome = str(input("Tudo certo, vamos começar,primeiro me fala seu nome:")).strip()
        try:
            peso = float(input("Digite seu peso: "))
            if peso <= 0:
                print("Peso inválido!")
                continue
            altura = float(input("Digite sua altura: "))
            if altura <= 0:
                print("Altura inválida!")
                continue

        except:
            print("Digite apenas números válidos!")
            continue
        imc = peso/ (altura ** 2)
        print(f"Seu IMC é: {imc :.2f}")
        if imc <18.5:
            print(f"\033[34mVocê está abaixo do peso ideal {nome}, o indicado seria você se alimentar melhor\033[m")
        elif imc >= 18.5 and imc < 25:
            print(f"\033[32mParabéns {nome}, você está com o peso ideal!\033[m")
        elif imc >= 25 and imc < 30:
            print(f"\033[33mVocê está SOBREPESO, {nome}\033[m")
        else:
            print("\033[31mVocê está com OBESIDADE!!\033[m")
            print("Dica importante: procure um nutricionista especializado e pratique algum tipo de exercício!!!")
    elif opcao == 2:
        print("\n" + "=" * 30)
        print("O QUE É IMC?")
        print("IMC é o Índice de Massa Corporal, é uma forma de ver se seu peso está adequado para a sua altura\n")
        print("A formula que usamos para calcular o IMC é: Peso / (Altura * Altura) ")
        print("\n" + "=" *30)
    elif opcao == 3:
        print("Obrigado por usar a calculadora")
        print("Até mais!!!")
        break
    else:
        print("\033[31mOpção inválida, tente novamente.\033[m")



