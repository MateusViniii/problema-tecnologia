senhas = [ ]
while true:
    print("\n===== GERENCIADOR DE SENHAS =====")
    print("1 - cadastrar senha")
    print("2 - consultar senha")
    print("3 - sair")

    opção = input("Escolha uma -opção: ")

    if opção == "1":
        plataforma = input("nome da plataforma")
        usuario = input("nome de usuário")
        senha = input("digite a sneha")

        cadastro = {
            "plataforma": plataforma,
            "usuário": usuario,
            "senha": senha
        }

        senhas.append(cadastro)

        print("senha cadastrada com sucesso ")

    elif opção == "2":
        if len(senhas) == 0:
            print(" nenhuma senha cadastrada ")
        else:
            for cadastro in senhas:
                print("\nplataforma:", cadastro["plataforma"])
                print("usuário:", cadastro["usuario"])
                print("senha:," cadastro["senha"])

    elif opção == "3":
        print("programa encerrado")
        break

    else:
        print("opção inválida")



    
