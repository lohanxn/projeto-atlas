def registrar_meta():
    nome = input("Qual é o seu nome? ")
    meta = input("Qual é a sua meta? ")

    with open("metas.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"Usuário: {nome} | Meta: {meta}\n")

    print("Meta registrada com sucesso!")


def ver_historico():
    print("\n--- Histórico de Metas ---")
    try:
        with open("metas.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                print(linha.strip())
    except FileNotFoundError:
        print("Nenhuma meta registrada ainda.")


while True:
    print("\n===== ATLAS v1 =====")
    print("1 - Registrar nova meta")
    print("2 - Ver histórico")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        registrar_meta()
    elif opcao == "2":
        ver_historico()
    elif opcao == "3":
        print("Encerrando Atlas...")
        break
    else:
        print("Opção inválida.")