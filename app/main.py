
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <h1>CT Lemos</h1>
    <p>Primeiro rascunho do sistema de controle de frequência</p>
    <p>Sistema de Cadastro de Alunos e Controle de Frequência</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
