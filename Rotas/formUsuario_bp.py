from flask import Blueprint, jsonify, session, redirect, render_template, g, request, send_file, send_from_directory
import sqlite3

bp = Blueprint('formUsuario_bp', __name__)


def ligar_banco():
    banco = g._database = sqlite3.connect('bancoOngAnimais.db')
    return banco


@bp.route('/usuarios')
def usuario():
    return render_template('usuario.html')

@bp.route("/usuarios/cadastrar",methods=["GET","POST"])
def cadastro_formulario_usuario():
    if request.method == "POST":
        nome_usuario = request.form["nome_usuario"]
        data_nascimento_usuario = request.form["data_nascimento_usuario"]
        telefone_usuario = request.form["telefone_usuario"]
        cpf_usuario = request.form["cpf_usuario"]
        email_usuario = request.form["email_usuario"]
        senha_usuario = request.form["senha_usuario"]
        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            "INSERT INTO Usuario (nome_usuario, data_nascimento_usuario, telefone_usuario,"
            " cpf_usuario, email_usuario,senha_usuario) VALUES ( ?, ?, ?, ?,?,?)",
            ( nome_usuario, data_nascimento_usuario, telefone_usuario, cpf_usuario, email_usuario,senha_usuario)
        )
        banco.commit()
        banco.close()
        return redirect("/usuarios")
    return render_template("usuario.html")