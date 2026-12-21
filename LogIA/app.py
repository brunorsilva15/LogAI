from contextlib import closing
from datetime import date
from pathlib import Path
import sqlite3

from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)
app.config["DATABASE"] = Path(__file__).parent / "logia.db"

FINALIDADES = ["Estudo", "Pesquisa", "Programação", "Revisão de texto", "Ideação", "Outra"]
CAMPOS = ("data", "disciplina", "atividade", "ferramenta", "finalidade", "descricao", "reflexao")


def conectar():
    """Abre o banco SQLite e permite acessar as colunas pelo nome."""
    conexao = sqlite3.connect(app.config["DATABASE"])
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela():
    with closing(conectar()) as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS registros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                disciplina TEXT NOT NULL,
                atividade TEXT NOT NULL,
                ferramenta TEXT NOT NULL,
                finalidade TEXT NOT NULL,
                descricao TEXT NOT NULL,
                reflexao TEXT NOT NULL DEFAULT ''
            )
        """)
        conexao.commit()


def validar(dados):
    """Retorna uma mensagem de erro, ou None se os dados forem válidos."""
    obrigatorios = CAMPOS[:-1]  # Apenas a reflexão é opcional.
    if any(not dados[campo] for campo in obrigatorios):
        return "Preencha todos os campos obrigatórios."

    try:
        if date.fromisoformat(dados["data"]).isoformat() != dados["data"]:
            return "Informe a data no formato válido."
    except ValueError:
        return "Informe uma data válida."

    if dados["finalidade"] not in FINALIDADES:
        return "Selecione uma finalidade válida."

    return None


def buscar_registro(id):
    with closing(conectar()) as conexao:
        registro = conexao.execute(
            "SELECT * FROM registros WHERE id = ?", (id,)
        ).fetchone()
    if registro is None:
        abort(404)
    return registro


@app.route("/")
def listar():
    with closing(conectar()) as conexao:
        registros = conexao.execute(
            "SELECT * FROM registros ORDER BY data DESC, id DESC"
        ).fetchall()

    mensagens = {
        "criado": "Registro cadastrado com sucesso.",
        "editado": "Registro atualizado com sucesso.",
        "excluido": "Registro excluído com sucesso."
    }
    mensagem = mensagens.get(request.args.get("status"))
    return render_template("index.html", registros=registros, mensagem=mensagem)


@app.route("/novo", methods=["GET", "POST"])
def cadastrar():
    dados = {"data": date.today().isoformat()}
    erro = None

    if request.method == "POST":
        dados = {campo: request.form.get(campo, "").strip() for campo in CAMPOS}
        erro = validar(dados)

        if erro is None:
            with closing(conectar()) as conexao:
                conexao.execute("""
                    INSERT INTO registros
                    (data, disciplina, atividade, ferramenta, finalidade, descricao, reflexao)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, tuple(dados[campo] for campo in CAMPOS))
                conexao.commit()
            return redirect(url_for("listar", status="criado"))

    return render_template("form.html", registro=dados, finalidades=FINALIDADES,
                           titulo="Novo registro", erro=erro)


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    dados = dict(buscar_registro(id))
    erro = None

    if request.method == "POST":
        dados = {campo: request.form.get(campo, "").strip() for campo in CAMPOS}
        erro = validar(dados)

        if erro is None:
            with closing(conectar()) as conexao:
                conexao.execute("""
                    UPDATE registros
                    SET data = ?, disciplina = ?, atividade = ?, ferramenta = ?,
                        finalidade = ?, descricao = ?, reflexao = ?
                    WHERE id = ?
                """, (*[dados[campo] for campo in CAMPOS], id))
                conexao.commit()
            return redirect(url_for("listar", status="editado"))

    return render_template("form.html", registro=dados, finalidades=FINALIDADES,
                           titulo="Editar registro", erro=erro)


@app.route("/declaracao/<int:id>")
def declaracao(id):
    registro = buscar_registro(id)
    data = date.fromisoformat(registro["data"]).strftime("%d/%m/%Y")

    texto = (
        f'Em {data}, utilizei a ferramenta de IA {registro["ferramenta"]} '
        f'na atividade "{registro["atividade"]}", da disciplina '
        f'{registro["disciplina"]}, para fins de {registro["finalidade"].lower()}. '
        f'A contribuição registrada da ferramenta foi a seguinte: {registro["descricao"]}'
    )

    if registro["reflexao"]:
        texto += f'\n\nReflexão sobre o aprendizado: {registro["reflexao"]}'

    return render_template("declaracao.html", registro=registro, texto=texto)


@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    buscar_registro(id)
    with closing(conectar()) as conexao:
        conexao.execute("DELETE FROM registros WHERE id = ?", (id,))
        conexao.commit()
    return redirect(url_for("listar", status="excluido"))


if __name__ == "__main__":
    criar_tabela()
    app.run()
