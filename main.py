import operacoes

def menu():
    print("=== CALCULADORA CLI ===")
    print("1 - Soma")
    print("2 - Subtracao")
    print("0 - Sair")
    return input("Escolha uma opcao: ")

if __name__ == "__main__":
    op = menu()
    if op == "1":
        print(operacoes.soma(10, 5))
    elif op == "2":
        print(operacoes.subtracao(10, 5))