import operacoes

def menu():
    print("=== CALCULADORA CLI ===")
    print("3 - Multiplicacao")
    print("4 - Divisao")
    print("0 - Sair")
    return input("Escolha uma opcao: ")

if __name__ == "__main__":
    op = menu()
    if op == "3":
        print(operacoes.multiplicacao(10, 5))
    elif op == "4":
        print(operacoes.divisao(10, 5))