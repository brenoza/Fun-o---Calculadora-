while True:
    print("1 - Soma")
      print("2 - Subtração")
    print("3 - Multiplicação")
      print("4 - Divisão")
    print("5 - Sair")

    opcao = input("Escolhe ai: ")

    if opcao == "5":
        break

    a = float(input("escreva o primeiro número: "))
    b = float(input("escreva o segundo número: "))

    if opcao == "1":
        print(a + b)

    elif opcao == "2":
        print(a - b)

    elif opcao == "3":
        print(a * b)

    elif opcao == "4":
        print(a / b)

    else:
        print("Opção erradissima")
