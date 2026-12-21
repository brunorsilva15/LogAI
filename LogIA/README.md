# LogIA — Diário acadêmico de uso de IA

**Projeto 1 · Sistemas de Informação · CESAR School · 2026.2**

Projeto individual de um sistema que permite a estudantes universitários registrar e consultar a utilização de ferramentas de inteligência artificial em atividades acadêmicas. O objetivo é apoiar a organização pessoal, a transparência sobre a contribuição da IA e a reflexão sobre o aprendizado. Após o feedback do Gem da disciplina, a proposta incorpora a geração de uma declaração textual editável a partir de um registro.

> **Escopo do MVP:** um CRUD de uma única entidade, com validação de dados e persistência em SQLite, acrescido de uma declaração textual baseada nos dados cadastrados. Não é um detector de IA, não verifica automaticamente a autenticidade dos relatos e não substitui as regras da instituição ou da disciplina.

## Como executar

Pré-requisitos: Python 3.10 ou superior e acesso ao terminal.

1. Clone o repositório ou extraia a pasta do projeto.
2. Abra o terminal dentro da pasta `LogIA`.
3. Instale a dependência e execute:

```bash
python -m pip install -r requirements.txt
python app.py
```

4. Acesse [http://127.0.0.1:5000](http://127.0.0.1:5000) no navegador.

O banco `logia.db` e a tabela de registros são criados automaticamente na primeira execução. Para encerrar, pressione Ctrl+C no terminal. Os registros permanecem no banco após o encerramento.

## 1. Desk Research

**Objetivo da pesquisa:** entender a adoção de IA generativa por estudantes universitários e investigar a necessidade de registrar seu uso de maneira transparente.

| Categoria | Fonte | Achado | Relação com o projeto |
|---|---|---|---|
| Dados — contexto internacional | HEPI, *Student Generative AI Survey 2026* [1] | Entre 1.054 estudantes universitários do Reino Unido, 95% declararam utilizar IA de alguma forma e 94% relataram usar IA generativa em trabalhos avaliativos. | A adoção expressiva indica que o uso acadêmico de IA precisa ser tratado como parte do processo de aprendizagem. |
| Notícia institucional e pesquisa — contexto brasileiro | UFMG, *Comissão de IA divulga relatório sobre uso dessa tecnologia pela comunidade acadêmica* (2025) [2] | O levantamento ouviu 2.241 participantes da comunidade acadêmica. Entre os 1.832 que preencheram integralmente a seção principal do questionário estavam 1.233 discentes que declararam utilizar IA. | O fenômeno também está presente no ensino superior brasileiro e apresenta diversidade de finalidades, contextos e desafios éticos. |
| Orientação de especialistas em ensino | Concordia University, *Generative AI teaching guidelines* [3] | As diretrizes apresentam formas de documentar o uso de IA em atividades acadêmicas, incluindo ferramentas, prompts, resultados incorporados ao trabalho e reflexões críticas. | A estrutura de um diário pessoal pode apoiar o registro da contribuição da IA e a reflexão sobre o aprendizado. |

**Síntese:** as fontes demonstram a presença da IA no cotidiano acadêmico e recomendam a transparência sobre seu uso. Contudo, a dificuldade específica de organizar registros dispersos não foi quantificada pelas três fontes e permanece uma hipótese de problema a validar com estudantes. O enunciado deste projeto, que exige declaração de uso de IA, constitui um exemplo concreto da relevância da documentação.

A solução proposta não pretende proibir nem estimular o uso indiscriminado de IA. Pretende facilitar a organização e incentivar o estudante a registrar sua própria participação em uma atividade. Os dados de pesquisas internacionais não são automaticamente generalizáveis ao CESAR School.

**Referências**

1. STEPHENSON, Rose; ARMSTRONG, Charlotte. *Student Generative Artificial Intelligence Survey 2026*. Higher Education Policy Institute, 12 mar. 2026. [Relatório](https://www.hepi.ac.uk/reports/student-generative-ai-survey-2026/).
2. UNIVERSIDADE FEDERAL DE MINAS GERAIS. *Comissão de IA divulga relatório sobre uso dessa tecnologia pela comunidade acadêmica*. 30 out. 2025. [Notícia e pesquisa institucional](https://www.ufmg.br/comunicacao/noticias/institucional/comissao-de-ia-divulga-relatorio-sobre-uso-dessa-tecnologia-pela-comunidade-academica/).
3. CONCORDIA UNIVERSITY. Centre for Teaching and Learning. *Generative AI teaching guidelines*. [Orientações de ensino](https://www.concordia.ca/ctl/digital-teaching/guidelines/gen-ai.html).

Fontes consultadas em 21 dez. 2026.

## 2. Canvas do Problema

| Campo do canvas | Descrição |
|---|---|
| **Tema** | Transparência no uso acadêmico da inteligência artificial. |
| **Problema cabeludo** | A IA está presente nas atividades acadêmicas e há orientações para documentar seu uso [1, 2, 3]. Entretanto, é plausível que estudantes tenham dificuldade de recuperar e organizar as contribuições da IA quando as informações permanecem em diferentes conversas, ferramentas e anotações. |
| **Público-alvo direto** | Estudantes universitários que utilizam ferramentas de IA para estudar, pesquisar ou desenvolver atividades acadêmicas. |
| **Público-alvo indireto** | Docentes e orientadores que recebem trabalhos e precisam compreender a participação da IA, quando esse registro é exigido. |
| **Gambiarras atuais (hipóteses)** | Consultar históricos de conversas, salvar prints isolados, anotar em documentos pessoais ou reconstruir de memória a contribuição da IA na entrega. |
| **Desafios para solucionar** | Registrar o uso imediatamente exige disciplina; diferentes disciplinas podem ter regras distintas; informações acadêmicas podem ser sensíveis; um registro manual depende da honestidade do estudante. |
| **Oportunidades** | Centralizar os registros, facilitar a consulta posterior, apoiar declarações transparentes e incentivar a reflexão sobre a contribuição humana no aprendizado. |

**Pergunta de projeto:** como facilitar o registro do uso de IA por estudantes universitários sem adicionar um processo complexo ao seu cotidiano?

## 3. Máquina do Tempo

| Passado — contexto | Presente — problema | Futuro — mundo ideal |
|---|---|---|
| Antes da popularização das ferramentas de IA generativa, estudantes recorriam a livros, artigos, mecanismos de busca e anotações para estudar. | A IA auxilia tarefas como explicação de conceitos, busca de informações e revisão textual. Seu uso é amplo, como mostram os levantamentos [1, 2]. | Estudantes documentam de forma simples a contribuição da IA por atividade, com histórico consultável e reflexão pessoal. |
| Registrar fontes consultadas já era parte da produção acadêmica. O avanço da IA acrescentou novas dúvidas sobre autoria e transparência. | Chats e anotações podem ficar dispersos; reconstruir o processo depois da entrega representa uma barreira possível. | O registro é realizado durante o trabalho, não apenas na entrega, e pode servir de base para declarações de uso de IA. |

**Causa:** incorporação de ferramentas generativas ao estudo e à produção de atividades, sem um formato pessoal uniforme de registro.

**Consequência possível:** perda do contexto sobre como a ferramenta foi utilizada e dificuldade de descrever sua contribuição.

**Visão de futuro:** um diário de registro simples, consultável e local, que apoie a organização e a responsabilidade acadêmica.

## 4. Ideação (6-3-5 individual) e Matriz Esforço × Impacto

Como a prova é individual, o método 6-3-5 foi adaptado para uma rodada de geração de três alternativas, sem simular participação de outras pessoas.

| Ideia | Descrição |
|---|---|
| A — Diário de uso acadêmico de IA | Registrar data, atividade, ferramenta, objetivo, contribuição e reflexão. |
| B — Gerenciador de verificação de fontes | Registrar referências e informações propostas por IA, anexando links e acompanhando a verificação. |
| C — Biblioteca de prompts acadêmicos | Organizar e reutilizar prompts por disciplina, objetivo e assunto. |

### Matriz Esforço × Impacto

Pontuação estimada de 1 a 5. Impacto: 1 a 3 menor, 4 a 5 maior. Esforço: 1 a 2 menor, 3 a 5 maior. A comparação considera o objetivo de transparência acadêmica e o prazo curto da prova, não resultados medidos com usuários.

|  | Esforço menor | Esforço maior |
|---|---|---|
| **Impacto maior** | **A · LogIA** (impacto 5, esforço 2) — escolhido | B · Verificação de fontes (impacto 4, esforço 3) |
| **Impacto menor** | C · Biblioteca de prompts (impacto 3, esforço 2) | Nenhuma das três propostas |

**Decisão:** o LogIA possui baixo esforço de implementação, pois exige apenas registros estruturados em uma tabela, e atende diretamente à necessidade de documentar o uso acadêmico de IA. A verificação de fontes demanda tratamento de evidências e estados; a biblioteca de prompts é útil para reaproveitamento, mas atende menos diretamente à transparência.

## 5. Don't Build This — validação e refinamento

A proposta foi submetida três vezes ao [Gem oficial da disciplina](https://gemini.google.com/gem/1RfojeGupH6d6o8dzS2PL7dLL_acArvbH?usp=sharing), indicado na Semana 7 como substituto do Don't Build This. As avaliações ocorreram em 21 de dezembro de 2026. As respectivas evidências são as capturas originais da ferramenta.

### Evolução da proposta

| Iteração | Nota | Feedback principal | Decisão |
|---|---:|---|---|
| 1 — Diário acadêmico inicial | 24/100 | O registro manual pode gerar atrito e baixo valor imediato. A avaliação também considerou eixos e hardware do projeto coletivo, diferentes do enunciado da prova final. | Esclarecer o escopo individual e acrescentar uma saída útil, sem integrar serviços externos. |
| 2 — Diário + declaração textual | **72/100** | A proposta ficou mais útil e adequada à prova final. A aceitação ainda depende da disciplina; declarações excessivamente genéricas e formatação mecânica são riscos. | **Proposta selecionada:** gerar uma declaração editável a partir de um registro e orientar o preenchimento de sua contribuição real. |
| 3 — Tentativa de expansão | 58/100 | Foram avaliados dois formatos de saída, nível de intervenção e maior detalhamento. A ferramenta apontou limitações dos templates e da adesão manual, sem melhora na avaliação. | Não ampliar o MVP: manter a alternativa da segunda iteração, mais simples e com melhor nota. |

**Evidências da validação:**

- [Avaliação 1 — 24/100](docs/validacao/01_avaliacao_24.webp)
- [Avaliação 2 — 72/100](docs/validacao/02_avaliacao_72.webp)
- [Avaliação 3 — 58/100](docs/validacao/03_avaliacao_58.webp)

### Análise crítica e mitigação

| Risco identificado | Mitigação no MVP |
|---|---|
| Preenchimento manual pode ser burocrático. | Registro por atividade, não por conversa; data preenchida automaticamente e finalidade selecionável. |
| O diário não oferece benefício imediato. | A declaração textual é gerada diretamente a partir de um registro salvo. |
| Declarações podem ser vagas ou mecânicas. | A descrição solicita a contribuição concreta da IA e o que foi revisado ou descartado; o texto gerado é editável e deve ser revisado pelo estudante. |
| O relato é autodeclaratório e não comprova autoria. | O sistema é uma ferramenta pessoal de organização e transparência, não de fiscalização. |
| O valor depende das regras da disciplina. | O público prioritário é composto por estudantes que precisam documentar o uso de IA. A interface orienta a conferir as regras antes da entrega. |
| Informações acadêmicas podem ser sensíveis. | Dados armazenados localmente, sem envio a terceiros; não registrar informações privadas ou sensíveis. |

### Decisão final

A meta de superar 80 pontos do material da Semana 7 não foi alcançada. A nota máxima efetivamente obtida foi 72/100; o último teste, de 58/100, não foi ocultado. O refinamento da segunda iteração foi selecionado porque agrega valor concreto com baixa complexidade, respeita o prazo e preserva o requisito da prova de um CRUD com uma única entidade.

**Versão final do LogIA:** diário acadêmico local para registrar a utilização da IA por atividade e gerar uma declaração textual editável com base no registro. Não há geração por outro modelo de IA: o texto é montado pelo próprio Python a partir de um template. Não há sincronização, auditoria automática, exportação em tabela nem classificação de nível de intervenção.

A avaliação do Gem é uma crítica automatizada da proposta; não substitui a validação com usuários reais. A implementação seguiu apenas os ajustes compatíveis com o MVP.

## 6. Canvas de Modelagem Prática e esboço das telas

### Contexto e proposta

- **Usuário:** estudante universitário.
- **Necessidade:** organizar informações sobre o uso de IA e refletir sobre o aprendizado.
- **Solução:** um diário local acessível pelo navegador, com geração de declaração textual por registro.
- **Entidade principal:** Registro.
- **Tecnologias:** Python, Flask, HTML, CSS e SQLite.

### Modelo de dados

| Campo | Tipo SQLite | Regra |
|---|---|---|
| id | INTEGER | Chave primária, gerada automaticamente |
| data | TEXT | Obrigatório; data válida no formato AAAA-MM-DD |
| disciplina | TEXT | Obrigatório |
| atividade | TEXT | Obrigatório |
| ferramenta | TEXT | Obrigatório |
| finalidade | TEXT | Obrigatório; opção de uma lista |
| descricao | TEXT | Obrigatório |
| reflexao | TEXT | Opcional |

### Requisitos funcionais

| ID | Prioridade | Requisito | Critério de aceite |
|---|---|---|---|
| RF01 | Essencial | Cadastrar um registro | Dados preenchidos e válidos são salvos na tabela. |
| RF02 | Essencial | Listar registros | Registros persistidos aparecem no histórico, do mais recente ao mais antigo. |
| RF03 | Essencial | Editar registro | O formulário abre preenchido com os dados atuais e permite salvá-los novamente. |
| RF04 | Essencial | Excluir registro | O registro selecionado é removido após confirmação. |
| RF05 | Essencial | Validar os dados | Dados obrigatórios vazios, datas inválidas ou finalidade não prevista não são aceitos. |
| RF06 | Desejável | Registrar uma reflexão | O estudante pode informar o que aprendeu ou revisou sem tornar esse campo obrigatório. |
| RF07 | Desejável — implementado após validação | Gerar declaração textual | Ao abrir um registro, o estudante recebe um texto montado com seus dados, pode editá-lo e copiá-lo sem alterar a tabela SQLite. |

### Requisitos não funcionais

- RNF01: armazenar os registros em arquivo SQLite local, sem necessidade de serviço externo.
- RNF02: disponibilizar interface responsiva com formulários rotulados.
- RNF03: manter o projeto executável com uma única dependência direta (Flask).
- RNF04: usar consultas SQL parametrizadas em operações com dados fornecidos pelo usuário.

Os requisitos foram derivados da Desk Research, do recorte do problema e da ideação. Não houve entrevista direta com o público nesta etapa.

### Operações e rotas

| Operação do CRUD | Rota | SQL |
|---|---|---|
| Create | GET/POST /novo | INSERT INTO |
| Read | GET / | SELECT |
| Update | GET/POST /editar/id | UPDATE ... WHERE id = ? |
| Delete | POST /excluir/id | DELETE ... WHERE id = ? |

A geração de declaração utiliza a rota complementar GET /declaracao/id. Ela consulta o registro e monta um texto; não cria uma nova entidade e não altera o banco.

### Esboços de baixa fidelidade

O cadastro e a edição compartilham o mesmo formulário. A exclusão requer confirmação antes de remover o registro.

![Esboços das telas e do fluxo do LogIA](docs/wireframes/fluxo.png)

[Esboço inicial em HTML](docs/wireframes/wireframes.html)

Após a validação, foi acrescentado um botão de declaração na listagem, que abre a tela de revisão:

![Esboço da declaração de uso](docs/wireframes/declaracao.png)

## 7. Implementação do CRUD

A aplicação possui rotas Flask no arquivo `app.py`, páginas HTML em `templates/` e estilos CSS em `static/`. O banco usa o módulo nativo `sqlite3`.

A função `validar()` é chamada no cadastro e na edição, garantindo que o back-end também valide os dados, mesmo quando a validação HTML é contornada. Consultas são executadas com parâmetros `?` e as operações de escrita são confirmadas com `commit()`.

A rota `declaracao()` consulta o registro pelo ID, formata a data, monta a declaração com os campos existentes e inclui a reflexão apenas quando informada. O botão de copiar usa a API de área de transferência do navegador; o texto editado na prévia não é gravado no banco.

**Limitações:** aplicativo local de usuário único. Não inclui login, sincronização, verificação automática de relatos nem políticas de segurança apropriadas para publicação na internet. Não devem ser registrados dados pessoais sensíveis.

### Testes automatizados

Execute:

```bash
python -m unittest -v
```

Os testes utilizam um arquivo SQLite temporário separado dos dados do usuário. A execução automatizada em 21/12/2026, durante a elaboração assistida por IA, apresentou sete testes aprovados ([saída real dos testes](docs/testes.txt)). Também foram exercitados no navegador o cadastro, a edição, o cancelamento e confirmação de exclusão, a consulta após recarregar, a geração e edição da declaração, a cópia da declaração e a exibição em tela pequena. O estudante deverá repetir esses testes localmente.

| Teste | Comportamento esperado |
|---|---|
| CRUD e persistência | Cria, consulta, altera e remove um registro; comprova gravação em disco. |
| Campo obrigatório | Rejeita uma atividade vazia. |
| Data inválida | Rejeita uma data inexistente. |
| Finalidade inválida | Rejeita uma finalidade fora da lista de opções. |
| Declaração com reflexão | Monta uma declaração com os dados persistidos e a reflexão. |
| Declaração sem reflexão | Omite a reflexão quando o campo está vazio. |
| ID inexistente e método inadequado | Retorna 404 para IDs inexistentes e 405 para exclusão via GET. |

## 8. Impressões de tela e declaração de uso de IA

Os prints foram capturados do aplicativo em execução, com registros de demonstração fictícios em um banco de teste separado. Não representam atividades acadêmicas reais do estudante.

> Os materiais de demonstração foram produzidos com auxílio de IA. O estudante deverá pessoalmente executar o projeto, testar as operações e conferir as evidências antes de enviar.

### Prints

- [Diário vazio](docs/prints/01_diario_vazio.png)
- [Cadastro](docs/prints/02_cadastro.png)
- [Listagem](docs/prints/03_listagem.png)
- [Edição](docs/prints/04_edicao.png)
- [Exclusão](docs/prints/05_exclusao.png)
- [Visualização em celular](docs/prints/06_mobile.png)
- [Declaração gerada e copiada](docs/prints/07_declaracao.png)

### Declaração de uso de IA

O ChatGPT foi utilizado neste projeto para apoiar a escolha e o refinamento da proposta, pesquisa de fontes secundárias, organização das etapas solicitadas, elaboração inicial do código e da interface, criação dos testes, documentação e preparação do roteiro de apresentação.

**Antes da entrega:** revisar o conteúdo e as fontes, executar e compreender o código, completar a declaração com as contribuições humanas efetivamente realizadas e conferir os prints da validação oficial do Gem. Não declarar testes ou resultados que não foram pessoalmente verificados.

### Vídeo

O roteiro sugerido está em [docs/roteiro_video.md](docs/roteiro_video.md). Inserir o link do vídeo gravado pelo estudante após a execução e revisão do projeto.
