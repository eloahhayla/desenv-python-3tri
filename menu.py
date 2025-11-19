import telaEstoque
while(True):
    print("## MENU PRINCIPAL ##")
    print("1. Ver estoque")
    print("2. Cadastrar produto")
    print("3. Atualizar produto")
    print("4. Deletar produto")

    opcao = int(input("Digite a opção desejada: "))
    if opcao == 1:
        telaEstoque.abrir()
    elif opcao == 2:
        print("Cadastro de produtos")
    elif opcao == 3:
        print("Atualização de produto")
    elif opcao == 4:
        print("Apagar produto")
    else:
        print("Opção inválida")