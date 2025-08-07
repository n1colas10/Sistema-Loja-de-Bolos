class Sistema:
    def __init__(self):
        self.usuarios = []
        self.pedidos = []
        self.logado = ''
        
    def set_logado(self, novo_logado):
        self.logado = novo_logado
        
    def isAdm(self):
        if self.logado == adm:
            return True
        return False
        
    def isFuncionario(self):
        permissao = self.logado.get_permissao()
        if permissao:
            return True
        else:
            return False
            
    def cadastrar(self, user):
        for usuario in self.usuarios:
            l = usuario.get_login()
            u = user.get_login()
            if l == u:
                return False
            
        if isinstance(user, Funcionario):
            if Sistema.isAdm(self):
                self.usuarios.append(user)
                return True
        else:
            self.usuarios.append(user)
            return True
        
        return False
        
    def login(self, login, senha):
        for user in self.usuarios:
            l = user.get_login()
            s = user.get_senha()
            if login == l and senha == s:
                Sistema.set_logado(self, user)
                return True
                
        l = adm.get_login()
        s = adm.get_senha()
            
        if login == l and senha == s:
            Sistema.set_logado(self, adm)
            return 0
            
        return False
    
    def get_clientes(self):
        clientes = []
        for user in self.usuarios:
            if isinstance(user, Cliente):
                clientes.append(user)
        return clientes
    
    def get_funcionarios(self):
        funcionarios = []
        for user in self.usuarios:
            if isinstance(user, Funcionario):
                funcionarios.append(user)
        return funcionarios
    
    def get_pedidos(self):
        pedidos = []
        for pedido in self.pedidos:
            pedidos.append(pedido)
        return pedidos
    
    def add_pedido(self, bolo):
        self.pedidos.append(bolo)
        
    def remover_pedido(self, bolo):
        if isinstance(self.logado, Funcionario) or self.logado == adm:
            self.pedidos.remove(bolo)
            return True
        else:
            return False

class Endereco:
    def __init__(self, rua, bairro, cidade, cep):
        self.__rua = rua
        self.__bairro = bairro
        self.__cidade = cidade
        self.__cep = cep
        
    def get_rua(self):
        teste = Sistema.isFuncionario()
        if teste:
            return self.__rua
        return False
    
    def get_cidade(self):
        teste = Sistema.isFuncionario()
        if teste:
            return self.__cidade
        return False
    
    def get_bairro(self):
        teste = Sistema.isFuncionario()
        if teste:
            return self.__bairro
        return False
    
    def get_cep(self):
        teste = Sistema.isFuncionario()
        if teste:
            return self.__cep
        return False
            
    def set_rua(self, nova_rua):
        teste = Sistema.isFuncionario()
        if teste:
            self.__rua = nova_rua
        return False
    
    def set_cidade(self, nova_cidade):
        teste = Sistema.isFuncionario()
        if teste:
            self.__cidade = nova_cidade
        return False
    
    def set_bairro(self, nova_bairro):
        teste = Sistema.isFuncionario()
        if teste:
            self.__bairro = nova_bairro
        return False
    
    def set_cep(self, nova_cep):
        teste = Sistema.isFuncionario()
        if teste:
            self.__cep = nova_cep
        return False
    
    def __str__(self):
        return f"Cidade: {self.__cidade} \n Bairro: {self.__bairro} \n Cidade: {self.__cidade} \n CEP: {self.__cep}"
    
class User():
    def __init__(self, nome:str, login:str, senha:str, endereco:Endereco):
        self.__nome = nome
        self.__login = login
        self.__senha = senha
        self.__endereco = endereco
        self.__permissao = False
        
    def get_nome(self):
        return self.__nome
    
    def get_login(self):
        return self.__login
    
    def get_senha(self):
        return self.__senha
    
    def get_permissao(self):
        return self.__permissao
    
    def get_endereco(self):
        return self.__endereco
    
    def set_nome(self, novo_nome):
        self.__nome = novo_nome
    
    def set_login(self, novo_login):
        self.__login = novo_login
        
    def set_senha(self, nova_senha):
        self.__senha = nova_senha
        
    def set_permissao(self, permissao):
        self.permissao = permissao
        
    def set_endereco(self, novo_endereco):
        self.endereco = novo_endereco
            
class Cliente(User):
    def __init__(self, nome, login, senha, endereco, preferencia):
        super().__init__(nome, login, senha, endereco)
        self.__preferencia = preferencia
        
    def get_preferencia(self):
        return self.__preferencia

class Funcionario(User):
    def __init__(self, nome, login, senha,endereco, salario):
        super().__init__(nome, login, senha, endereco)
        self.__salario = salario
        self.set_permissao(True)
    
    def get_salario(self):
        return self.__salario
    
class Bolo():
    def __init__(self, recheio, cobertura, tamanho):
        self.recheio = recheio
        self.cobertura = cobertura
        self.tamanho = tamanho
        
    def __str__(self):
        return f'Recheio: {self.recheio}\nCobertura: {self.cobertura}\nTamanho: {self.tamanho}'

adm = User('adm', 'adm', '123', None)