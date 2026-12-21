import sqlite3
import tempfile
import unittest
from pathlib import Path

from app import app, criar_tabela


class TesteCRUD(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.banco = Path(self.pasta.name) / "teste.db"
        self.banco_anterior = app.config["DATABASE"]
        app.config["DATABASE"] = self.banco
        app.config["TESTING"] = True
        criar_tabela()
        self.cliente = app.test_client()
        self.dados = {
            "data": "2026-12-21",
            "disciplina": "Projeto 1",
            "atividade": "Projeto final",
            "ferramenta": "ChatGPT",
            "finalidade": "Programação",
            "descricao": "Entender o funcionamento de rotas Flask.",
            "reflexao": "Consegui explicar o código."
        }

    def tearDown(self):
        app.config["DATABASE"] = self.banco_anterior
        self.pasta.cleanup()

    def test_crud_e_persistencia(self):
        resposta = self.cliente.get("/")
        self.assertIn("Seu diário começa aqui", resposta.get_data(as_text=True))

        # CREATE
        resposta = self.cliente.post("/novo", data=self.dados, follow_redirects=True)
        self.assertIn("Registro cadastrado", resposta.get_data(as_text=True))

        # READ: nova conexão confirma que os dados foram salvos em disco.
        conexao = sqlite3.connect(self.banco)
        linha = conexao.execute("SELECT id, atividade FROM registros").fetchone()
        conexao.close()
        id = linha[0]
        self.assertEqual(linha[1], "Projeto final")
        self.assertIn("Projeto final", self.cliente.get("/").get_data(as_text=True))

        # UPDATE
        self.dados["atividade"] = "Projeto final revisado"
        resposta = self.cliente.post(f"/editar/{id}", data=self.dados, follow_redirects=True)
        self.assertIn("Projeto final revisado", resposta.get_data(as_text=True))

        # DELETE
        resposta = self.cliente.post(f"/excluir/{id}", follow_redirects=True)
        self.assertIn("Registro excluído", resposta.get_data(as_text=True))
        self.assertNotIn("Projeto final revisado", self.cliente.get("/").get_data(as_text=True))

    def test_campo_obrigatorio(self):
        self.dados["atividade"] = " "
        resposta = self.cliente.post("/novo", data=self.dados)
        self.assertIn("Preencha todos os campos", resposta.get_data(as_text=True))

    def test_data_invalida(self):
        self.dados["data"] = "2026-02-30"
        resposta = self.cliente.post("/novo", data=self.dados)
        self.assertIn("Informe uma data válida", resposta.get_data(as_text=True))

    def test_finalidade_invalida(self):
        self.dados["finalidade"] = "Inválida"
        resposta = self.cliente.post("/novo", data=self.dados)
        self.assertIn("Selecione uma finalidade válida", resposta.get_data(as_text=True))

    def test_declaracao(self):
        self.cliente.post("/novo", data=self.dados)
        resposta = self.cliente.get("/declaracao/1")
        self.assertEqual(resposta.status_code, 200)
        texto = resposta.get_data(as_text=True)
        self.assertIn("21/12/2026", texto)
        self.assertIn("Projeto final", texto)
        self.assertIn("ChatGPT", texto)
        self.assertIn("Reflexão sobre o aprendizado", texto)
        self.assertIn(self.dados["descricao"], texto)

    def test_declaracao_sem_reflexao(self):
        self.dados["reflexao"] = ""
        self.cliente.post("/novo", data=self.dados)
        resposta = self.cliente.get("/declaracao/1")
        self.assertEqual(resposta.status_code, 200)
        self.assertNotIn("Reflexão sobre o aprendizado", resposta.get_data(as_text=True))

    def test_registro_inexistente(self):
        self.assertEqual(self.cliente.get("/editar/999").status_code, 404)
        self.assertEqual(self.cliente.get("/declaracao/999").status_code, 404)
        self.assertEqual(self.cliente.post("/excluir/999").status_code, 404)
        self.assertEqual(self.cliente.get("/excluir/999").status_code, 405)


if __name__ == "__main__":
    unittest.main()
