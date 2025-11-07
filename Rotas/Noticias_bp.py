from flask import Blueprint, jsonify, session, redirect, render_template, g, request, send_file, send_from_directory
import sqlite3

bp = Blueprint('Noticias_bp', __name__)


def ligar_banco():
    banco = g._database = sqlite3.connect('bancoOngAnimais.db')
    return banco

@bp.route('/noticias')
def noticias():
        return render_template('noticias.html')