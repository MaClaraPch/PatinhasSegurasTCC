from flask import Blueprint, jsonify, session, redirect, render_template, g, request, send_file, send_from_directory
import sqlite3

bp = Blueprint('formCampanha_bp', __name__)


def ligar_banco():
    banco = g._database = sqlite3.connect('bancoOngAnimais.db')
    return banco

@bp.route('/campanhas')
def campanhas():
        return render_template('campanhas.html')

@bp.route('/campanhas/formulario_campanha')
def cadastro_form_campanha():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute(
        "SELECT id_usuario, nome_usuario, data_nascimento_usuario, telefone_usuario, cpf_usuario, email_usuario  FROM Usuario ORDER BY nome_usuario")
    usuario = cursor.fetchall()
    banco.close()
    return render_template("formCampanha.html", usuario=usuario)

@bp.route("/campanhas/formulario_campanha/cadastrar",methods=["GET","POST"])
def campanhas_cadastro():
    if request.method == "POST":
        cidade_campanha = request.form["cidade_campanha"]
        estado_campanha = request.form["estado_campanha"]
        participar_campanha = request.form["participar_campanha"]
        id_usuario = request.form["nome"]
        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            "INSERT INTO FormularioCampanhas (cidade_campanha, estado_campanha, participar_campanha, id_usuario) VALUES (?, ?, ?, ?)",
            (cidade_campanha, estado_campanha, participar_campanha,id_usuario)
        )
        banco.commit()
        banco.close()
        return redirect("/campanhas/formulario_campanha")
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute(
        "SELECT id_usuario, nome_usuario, data_nascimento_usuario, telefone_usuario, cpf_usuario, email_usuario  FROM Usuario ORDER BY nome_usuario")
    usuario = cursor.fetchall()
    banco.close()
    return render_template("formCampanha.html", usuario=usuario)