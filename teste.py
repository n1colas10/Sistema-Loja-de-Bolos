from biblioteca import *

sistema = Sistema()

login = sistema.login('adm', '123')

if login == 0:
    print('bem vindo adm')
elif login == True:
    print('login feito com sucesso')
else:
    print('algo deu errado')

def test_user():
    endereco = Endereco('rua dos loucos', 'novo horizonte', 'jardim', '59343000')

    cliente1 = Cliente('nicolas', 'nick', '111', endereco, 'chocolate')
    cliente2 = Cliente('monique', 'moni', '222', endereco, 'cenoura')
    cliente3 = Cliente('emilly', 'emik08', '333', endereco, 'morango')
    cliente4 = Cliente('monique', 'moni', '222', endereco, 'cenoura') #repetido
    
    funcionario1 = Funcionario('Ojuara', 'Oju', '123', endereco, 1300.00)
    funcionario2 = Funcionario('Josefina', 'Josy_20', '777', endereco, 3000.00)

    sistema.cadastrar(cliente1)
    sistema.cadastrar(cliente2)
    sistema.cadastrar(cliente3)
    sistema.cadastrar(cliente4) #não deve cadastrar
    sistema.cadastrar(funcionario1)
    sistema.cadastrar(funcionario2)

    clientes = sistema.get_clientes()

    for user in clientes:
        nome = user.get_nome()
        login = user.get_login()
        preferencia = user.get_preferencia()
        print(f'{nome}    |    {login} = Preferencia: {preferencia}')
    
    funcionarios = sistema.get_funcionarios()
    
    for user in funcionarios:
        nome = user.get_nome()
        login = user.get_login()
        salario = user.get_salario()
        print(f'{nome}    |    {login} - Salário: {salario}')
    
    #teste de imprimir endereço
    endereco = cliente1.get_endereco()
    print(f'|Endereco|\n{endereco}')

    login = input('Login: ')
    senha = input('Senha: ')

    check = sistema.login(login, senha)

    if check:
        print('Seja bem vindo')
    else:
        print('login ou senha incorretos')
    
    
def test_bolo():
    bolo1 = Bolo('Ninho', 'Chocolate', 'M')
    bolo2 = Bolo('Geleia', 'Chantily', 'P')
    bolo3 = Bolo('Morango', 'Chocolate', 'G')
    sistema.add_pedido(bolo1)
    sistema.add_pedido(bolo2)
    sistema.add_pedido(bolo3)
    
    #listar pedidos
    pedidos = sistema.get_pedidos()
    for pedido in pedidos:
        print(f'BOLO {pedidos.index(pedido)+1}')
        print(pedido)
        print('--------------------------------')
        
    #remover o bolo 2
    sistema.remover_pedido(bolo2)
    
    #imprimir sem o pedido removido
    pedidos = sistema.get_pedidos()
    for pedido in pedidos:
        print(f'BOLO {pedidos.index(pedido)+1}')
        print(pedido)
        print('--------------------------------')
        
test_user()

