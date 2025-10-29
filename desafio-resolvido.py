from textwrap import dedent

def saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        return saldo, extrato, numero_saques, False, "Operação falhou! Você não tem saldo suficiente."
    elif excedeu_limite:
        return saldo, extrato, numero_saques, False, "Operação falhou! O valor do saque excede o limite."
    elif excedeu_saques:
        return saldo, extrato, numero_saques, False, "Operação falhou! Número máximo de saques excedido."
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        return saldo, extrato, numero_saques, True, "Saque realizado com sucesso."
    else:
        return saldo, extrato, numero_saques, False, "Operação falhou! O valor informado é inválido."


def deposito(saldo, valor, extrato):
 
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        return saldo, extrato, True, "Depósito realizado com sucesso."
    else:
        return saldo, extrato, False, "Operação falhou! O valor informado é inválido."


def extrato(saldo, /, *, extrato):
    
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


def criar_usuario(usuarios):
    
    cpf = input("Informe o CPF (somente números): ")
    
    # Verifica se usuário já existe
    usuario_existente = filtrar_usuario(cpf, usuarios)
    if usuario_existente:
        return False, "Já existe usuário com esse CPF!"
    
    nome = input("Informe o nome completo: ")
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (logradouro, numero - bairro - cidade/sigla estado): ")
    
    usuarios.append({
        "nome": nome,
        "data_nascimento": data_nascimento,
        "cpf": cpf,
        "endereco": endereco
    })
    
    return True, "Usuário criado com sucesso!"


def filtrar_usuario(cpf, usuarios):
    
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None


def criar_conta(agencia, numero_conta, usuarios, contas):
   
    cpf = input("Informe o CPF do usuário: ")
    usuario = filtrar_usuario(cpf, usuarios)
    
    if not usuario:
        return False, "Usuário não encontrado, fluxo de criação de conta encerrado!"
    
    conta = {
        "agencia": agencia,
        "numero_conta": numero_conta,
        "usuario": usuario
    }
    
    contas.append(conta)
    return True, "Conta criada com sucesso!"


def listar_contas(contas):
    if not contas:
        print("Nenhuma conta cadastrada.")
        return
    
    print("\n================ CONTAS ================")
    for conta in contas:
        linha = f"""\
            Agência:\t{conta['agencia']}
            C/C:\t\t{conta['numero_conta']}
            Titular:\t{conta['usuario']['nome']}
        """
        print(dedent(linha))
    print("========================================")


def main():

    menu = """
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [nc] Nova conta
    [lc] Listar contas
    [nu] Novo usuário
    [q] Sair

    => """
    
    saldo = 0
    limite = 500
    extrato_texto = ""
    numero_saques = 0
    LIMITE_SAQUES = 3
    AGENCIA = "0001"
    
    usuarios = []
    contas = []
    numero_conta = 1
    
    while True:
        opcao = input(menu).strip().lower()
        
        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))
            saldo, extrato_texto, sucesso, mensagem = deposito(saldo, valor, extrato_texto)
            print(mensagem)
            
        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))
            saldo, extrato_texto, numero_saques, sucesso, mensagem = saque(
                saldo=saldo,
                valor=valor,
                extrato=extrato_texto,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES
            )
            print(mensagem)
            
        elif opcao == "e":
            extrato(saldo, extrato=extrato_texto)
            
        elif opcao == "nu":
            sucesso, mensagem = criar_usuario(usuarios)
            print(mensagem)
            
        elif opcao == "nc":
            sucesso, mensagem = criar_conta(AGENCIA, numero_conta, usuarios, contas)
            if sucesso:
                numero_conta += 1
            print(mensagem)
            
        elif opcao == "lc":
            listar_contas(contas)
            
        elif opcao == "q":
            break
            
        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")


if __name__ == "__main__":
    main()