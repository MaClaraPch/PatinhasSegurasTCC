from flask import Blueprint, render_template, g, request, send_file, send_from_directory
import sqlite3

bp = Blueprint('Adocao_bp', __name__)


def ligar_banco():
    banco = g._database = sqlite3.connect('bancoOngAnimais.db')
    return banco

@bp.route('/adocao')
def adocao():
        return render_template('adocao.html')

@bp.route('/adocao_dois')
def adocao_dois():
    return render_template('adocao2.html')

@bp.route('/detalhes_animais')
def detalhes_animais():
    return render_template('detalhesAdocao.html')