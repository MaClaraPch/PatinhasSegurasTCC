from flask import Flask,render_template,request,redirect,g,session,flash, url_for
import sqlite3
from Rotas import formContato_bp
from Rotas import formCampanha_bp
from Rotas import formUsuario_bp
from Rotas import Noticias_bp
from Rotas import Adocao_bp


app = Flask(__name__)
app.register_blueprint(formContato_bp.bp)
app.register_blueprint(formUsuario_bp.bp)
app.register_blueprint(formCampanha_bp.bp)
app.register_blueprint(Noticias_bp.bp)
app.register_blueprint(Adocao_bp.bp)

def ligar_banco():
    banco = g._database = sqlite3.connect('bancoOngAnimais.db')
    return banco

@app.teardown_appcontext
def fechar_banco(exception):
    banco = ligar_banco()
    banco.close()

@app.get('/')
def home():
        return render_template('index.html')

@app.get('/doacao')
def doacao():
        return render_template('doacoes.html')

if __name__ == '__main__':
    app.run()
