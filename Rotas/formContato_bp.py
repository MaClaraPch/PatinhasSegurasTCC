from flask import Blueprint, jsonify, session, redirect, render_template, g, request, send_file, send_from_directory
import sqlite3

bp = Blueprint('formContato_bp', __name__)


def ligar_banco():
    banco = g._database = sqlite3.connect('bancoOngAnimais.db')
    return banco


@bp.route('/contato')
def contato():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT id_usuario, nome_usuario, email_usuario FROM Usuario ORDER BY nome_usuario")
    usuario = cursor.fetchall()
    banco.close()
    return render_template("contato.html", usuario=usuario)

@bp.route("/contato/cadastrar",methods=["GET","POST"])
def cadastro_form_contato():
    if request.method == "POST":
        mensagem_contato = request.form["mensagem_contato"]
        id_usuario = request.form["nome"]
        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            "INSERT INTO Contato (id_usuario,mensagem_contato) VALUES (?,?)",
            (id_usuario,mensagem_contato)
        )
        banco.commit()
        banco.close()
        return redirect("/contato")
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT id_usuario, nome_usuario, email_usuario FROM Usuario ORDER BY nome_usuario")
    usuario = cursor.fetchall()
    banco.close()
    return render_template("contato.html", usuario=usuario)