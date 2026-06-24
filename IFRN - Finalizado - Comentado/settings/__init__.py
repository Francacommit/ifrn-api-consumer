# Importa a classe DataFrame da biblioteca pandas
from pandas import DataFrame
# Importa a função get da biblioteca requests
from requests import get

# Define a classe BancoDados
class BancoDados():
    # Método construtor (__init__) da classe BancoDados
    def __init__(self, link):
        """
        Inicializa a classe BancoDados com o link da API.

        Parâmetros:
        - link (str): O link da API que fornece os dados.
        """
        # Atribui o link da API à instância da classe
        self.link = link
        # Inicializa uma lista vazia para armazenar os dados
        self.dados = []

    # Método para verificar se a requisição à API é bem-sucedida
    def verificar(self):
        """
        Verifica se a requisição para o link da API é bem-sucedida (status 200).

        Retorna:
        - bool: True se a requisição for bem-sucedida, False caso contrário.
        """
        # Faz uma requisição para o link da API
        resposta = get(self.link)
        # Verifica se o status code da resposta é 200 (OK)
        if resposta.status_code == 200:
            return True
        return False

    # Método para realizar a requisição à API e converter os dados em um DataFrame
    def requisição(self):
        """
        Realiza uma requisição à API e converte os dados JSON em um DataFrame do pandas.
        """
        # Faz uma requisição à API
        requisição = get(self.link)
        # Converte os dados JSON da resposta em um DataFrame
        dataframe = DataFrame(requisição.json())
        # Atribui o DataFrame à instância da classe
        self.dataframe = dataframe

    # Método para substituir valores None por '-' em todos os itens da lista de dados
    def remover_none(self):
        """
        Substitui valores None por '-' em todos os itens da lista de dados.
        """
        # Itera sobre os itens da lista de dados
        for item in self.dados:
            # Itera sobre as chaves e valores do dicionário do item
            for chave, valor in item.items():
                # Substitui valores None por '-'
                if valor is None:
                    item[chave] = '-'

    # Método para realizar o tratamento dos dados do DataFrame
    def tratamento(self, tipo='professores OU cursos', opções=[]):
        """
        Realiza o tratamento dos dados do DataFrame, convertendo-os em um formato desejado.

        Parâmetros:
        - tipo (str): O tipo de dados ('professores' ou 'cursos').
        - opções (list): Uma lista contendo os nomes das colunas desejadas.

        Retorna:
        - list: Lista de dicionários com os dados tratados.
        """
        # Inicializa um contador
        contador = 0
        # Itera enquanto o contador for menor que o número de linhas no DataFrame
        while self.dataframe.shape[0] > contador:
            dados = {}
            # Define a quantidade de variáveis com base no tipo de dados
            if tipo.lower() == 'cursos':
                quantidade_variaveis = 6
            else:
                quantidade_variaveis = 8
            # Itera sobre as variáveis desejadas
            for c in range(0, quantidade_variaveis):
                dados[opções[c]] = self.dataframe.loc[contador, opções[c]]

            # Tratamento específico para cursos
            if tipo == 'cursos':
                # Cria um link personalizado
                dados['link'] = dados[opções[0]].lower().replace(' ', '-')
                materias = []
                # Filtra e coleta as matérias únicas
                for materia in dados[opções[5]]:
                    if materia not in materias:
                        materias.append(materia['nome'])
                dados[opções[5]] = materias
                # Adiciona os dados tratados à lista de dados
                if materias:
                    if self.dados:
                        if dados[opções[0]] not in self.dados[:]:
                            self.dados.append(dados)
                    else:
                        self.dados.append(dados)
            # Tratamento específico para professores
            else:
                # Cria a URL completa para a foto do professor
                dados['url_foto_75x100'] = 'https://suap.ifrn.edu.br' + dados['url_foto_75x100']
                # Adiciona os dados tratados à lista de dados
                self.dados.append(dados)
            # Incrementa o contador
            contador += 1
        # Retorna a lista de dados tratados
        return self.dados
