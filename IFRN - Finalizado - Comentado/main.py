# Importa as bibliotecas Flask para construção da aplicação web, render_template para renderização de templates e request para manipulação de requisições HTTP
from flask import Flask, render_template, request
# Importa a classe BancoDados do módulo settings
from settings import BancoDados

# Instância objetos da classe BancoDados para os dados de cursos e professores, fornecendo as URLs das APIs correspondentes
cursos = BancoDados('https://dados.ifrn.edu.br/dataset/7b48f9d0-205d-46b1-8225-a3cc7d3973ff/resource/fe0e9d2c-1c02-4625-b692-13edcc3380ae/download/dados_extraidos_recursos_cursos-ofertados.json')

professores = BancoDados('https://dados.ifrn.edu.br/dataset/0c5c1c1a-7af8-4f24-ba37-a9eda0baddbb/resource/c3f64d5b-f2df-4ef2-8e27-fb4f10a7c3ea/download/dados_extraidos_recursos_servidores.json')

# Verifica se houve erro ao consultar a API
if professores.verificar() != True or cursos.verificar() != True:
    print('Erro ao consultar a API. Verifique a conexão com a internet ou a URL da API.')
else:
    # Faz requisições para obter os dados da API
    cursos.requisição()
    professores.requisição()

    # Realiza o tratamento dos dados obtidos
    cursos_dados = cursos.tratamento('cursos', ['descricao', 'modalidade', 'carga_horaria', 'coordenador', 'diretoria', 'componentes_curriculares'])
    
    professores_dados = professores.tratamento('professores', ['nome', 'campus', 'url_foto_75x100', 'matricula', 'cargo', 'categoria', 'setor_siape', 'jornada_trabalho'])

    # Remove valores nulos (None) nos dados
    cursos.remover_none()
    professores.remover_none()

    # Cria uma instância da classe Flask
    app = Flask(__name__)

    # Define uma rota para a página inicial
    @app.route('/')
    def inicial():
        return render_template('index.html')

    # Define uma rota para a página de cursos
    @app.route('/cursos')
    def cursos():
        breadcrumb = [('Home', '/')]
        return render_template('page-cursos.html', html_cursos=cursos_dados, breadcrumb=breadcrumb)

    # Define uma rota para a página de um curso específico
    @app.route('/cursos/<cursopath>')
    def curso(cursopath):
        for curso in cursos_dados:
            if curso['link'] == cursopath:
                breadcrumb = [('Home', '/'), ('Cursos', '/cursos')]
                return render_template('single-cursos.html', html_cursos=curso, breadcrumb=breadcrumb)

    # Define uma rota para a página de professores
    @app.route('/professores')
    def professores():
        breadcrumb = [('Home', '/')]
        return render_template('page-servidores.html', html_professores=professores_dados, breadcrumb=breadcrumb)

    # Define um manipulador de erro para a página 404
    @app.errorhandler(404)
    def pagina_error(error):
        return render_template('page-404.html'), 404

    # Inicia a aplicação Flask em modo de depuração
    if __name__ == '__main__':
        app.run(debug=True)