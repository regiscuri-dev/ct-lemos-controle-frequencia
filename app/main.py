
from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>CT Lemos - Controle de Frequência</title>
    </head>
    <body>
        <h1>CT Lemos</h1>
        <p>Sistema de Cadastro de Alunos e Controle de Frequência</p>
        <p>Funcionalidades: cadastro de alunos, registro de frequência e consulta de histórico.</p>
        <p>Projeto em desenvolvimento para apoiar a organização do CT Lemos.</p>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
