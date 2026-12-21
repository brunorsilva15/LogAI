# Roteiro sugerido — vídeo de até 5 minutos

**Duração prevista:** 4 min 30 s. Fale naturalmente; não é necessário decorar o texto. O professor avaliará seu domínio efetivo do código.

## 0:00 – 0:35 | Problema e proposta

- Apresente o LogIA, diário de uso acadêmico de IA.
- Explique que o uso de IA é amplo e que a documentação pode contribuir para a transparência acadêmica.
- Cite o relatório HEPI de 2026: 94% dos 1.054 universitários britânicos consultados haviam usado IA generativa em trabalhos avaliativos.
- Objetivo do sistema: guardar as atividades e a contribuição da ferramenta em um local.

## 0:35 – 1:00 | Modelagem e tecnologia

- Mostrar que há uma entidade, `Registro`, com ID e sete campos.
- Explique: Flask recebe as requisições; SQLite armazena os dados; os templates exibem as telas; CSS organiza a aparência.
- Não há login nem API externa.

## 1:00 – 2:40 | Demonstração

1. Abra o LogIA iniciado com `python app.py`.
2. Clique em **Novo registro**.
3. Preencha data, disciplina, atividade, ferramenta, finalidade e descrição; adicione uma reflexão se quiser.
4. Salve e mostre a listagem.
5. Edite a atividade ou a reflexão e confirme a alteração.
6. Atualize a página. Se houver tempo, pare e reinicie o aplicativo para demonstrar a persistência.
7. Clique em excluir. Mostre a confirmação; cancele uma vez para demonstrar que o item permanece e depois confirme a remoção.
8. Mostre que um campo obrigatório vazio não pode ser salvo.

## 2:40 – 4:10 | Explicação de código

Abra `app.py`. Mostre e explique o trecho da função `cadastrar()`:

- `@app.route("/novo", methods=["GET", "POST"])`: define a URL e os dois métodos. GET exibe o formulário; POST recebe os dados enviados.
- `request.form.get(...).strip()`: recupera e limpa espaços dos campos.
- `validar(dados)`: confere campos obrigatórios, data e finalidade.
- `conexao.execute(..., tuple(...))`: executa o INSERT em SQLite. Os sinais de interrogação (`?`) são parâmetros, evitando concatenar o conteúdo do formulário ao SQL.
- `conexao.commit()`: grava a alteração no arquivo do banco.
- `redirect(url_for("listar", status="criado"))`: retorna à listagem após salvar e permite exibir a mensagem de sucesso.

Mostre rapidamente que a edição usa UPDATE e a exclusão usa DELETE com o ID. A listagem usa SELECT; assim, as quatro operações estão implementadas. A rota da declaração busca o registro, formata os dados em texto e entrega esse texto a um template HTML; não cria tabela nova nem usa IA.

## 4:10 – 4:30 | Encerramento e transparência

- Demonstre que o MVP atende ao escopo de uma única entidade.
- Comente os limites: protótipo local, sem contas, sem auditoria automática.
- Explique de forma honesta em quais partes utilizou IA e quais partes você revisou, testou ou adaptou pessoalmente.
- Mostre rapidamente o README e as três avaliações oficiais (24, 72 e 58). Explique a escolha da versão que obteve 72 e a decisão de não ampliar o escopo.

## Antes de gravar

- [ ] Executar o aplicativo localmente e entender o fluxo de cada rota.
- [ ] Testar o CRUD sem depender do roteiro.
- [ ] Conferir a explicação de SQL parametrizado, `commit()` e persistência.
- [ ] Conferir os três prints de avaliação na etapa 5.
- [ ] Ensaiar com cronômetro.
- [ ] Conferir que o professor tem acesso ao repositório e ao vídeo.
