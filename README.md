# DocQuery

**Sistema de consulta inteligente de documentos PDF utilizando Inteligência Artificial e RAG (Retrieval-Augmented Generation).**

O DocQuery é uma API REST desenvolvida em Python com FastAPI, que permite aos usuários enviar documentos PDF e realizar perguntas sobre seu conteúdo utilizando Inteligência Artificial.

O projeto utiliza processamento de documentos, divisão de textos em chunks, geração de embeddings e busca semântica para recuperar informações relevantes e fornecer contexto ao modelo de linguagem, tornando as respostas mais direcionadas ao conteúdo dos documentos.

## Funcionalidades

- **Autenticação de usuários:** cadastro e login com autenticação baseada em JWT.
- **Segurança:** armazenamento de senhas utilizando hash com Argon2.
- **Upload de documentos:** recebimento e validação de arquivos PDF.
- **Extração de texto:** processamento do conteúdo dos documentos utilizando PyMuPDF.
- **Chunking:** divisão do conteúdo em fragmentos menores para facilitar a recuperação de informações.
- **Embeddings:** transformação de textos em representações vetoriais.
- **Busca semântica:** recuperação de fragmentos relevantes utilizando ChromaDB.
- **Inteligência Artificial:** integração com Google Gemini para responder perguntas com base no conteúdo recuperado.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| FastAPI | Desenvolvimento da API REST |
| MySQL | Banco de dados relacional |
| SQLAlchemy | ORM e interação com o banco |
| Pydantic | Validação e estruturação de dados |
| JWT | Autenticação e autorização |
| Argon2 | Hash de senhas |
| PyMuPDF | Extração de texto de PDFs |
| ChromaDB | Banco de dados vetorial |
| Google Gemini | Geração de respostas com IA |
| Sentence Transformers | Geração de embeddings |
| Poetry | Gerenciamento de dependências |
| Git e GitHub | Versionamento de código |

## Como funciona

O DocQuery utiliza uma arquitetura baseada em RAG (Retrieval-Augmented Generation).

O fluxo de processamento funciona da seguinte maneira:

1. O usuário realiza o upload de um documento PDF.
2. A API valida o arquivo e extrai seu conteúdo textual.
3. O texto é dividido em chunks para facilitar o processamento.
4. São gerados embeddings para representar semanticamente os fragmentos.
5. Os vetores e seus respectivos documentos são armazenados no ChromaDB.
6. Quando o usuário envia uma pergunta, também é gerado um embedding para ela.
7. O ChromaDB realiza uma busca semântica e recupera os fragmentos mais relevantes.
8. O contexto recuperado é enviado ao Google Gemini.
9. O modelo utiliza as informações encontradas para elaborar uma resposta.

## Arquitetura RAG

O projeto utiliza três etapas principais:

**1. Processamento e armazenamento**

Extração do conteúdo dos PDFs, divisão em chunks e geração de embeddings para armazenamento vetorial.

**2. Recuperação de informações**

Conversão da pergunta do usuário em embedding e recuperação dos trechos semanticamente mais relevantes utilizando ChromaDB.

**3. Geração de respostas**

Envio do contexto recuperado e da pergunta ao Google Gemini para gerar uma resposta fundamentada no documento.

## Instalação e execução

### Pré-requisitos

- Python 3.13+
- MySQL
- Poetry
- Chave de API do Google Gemini

### 1. Clone o repositório

```bash
git clone https://github.com/gabrielluzio/DocsQuery.git
```

### 2. Entre na pasta do projeto

```bash
cd DocsQuery
```

### 3. Instale as dependências

```bash
poetry install
```

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto e configure as credenciais necessárias:

```env
DATABASE_URL=sua_url_de_conexao_mysql
SECRET_KEY=sua_chave_secreta
GEMINI_API_KEY=sua_chave_api
```

### 5. Execute a aplicação

```bash
poetry run uvicorn main:app --reload
```

A API estará disponível em:

```text
http://127.0.0.1:8000
```

A documentação interativa dos endpoints pode ser acessada pelo Swagger:

```text
http://127.0.0.1:8000/docs
```

## Objetivos de desenvolvimento

O DocQuery é um projeto de aprendizado e desenvolvimento contínuo, com foco em aprofundar conhecimentos em:

- Desenvolvimento de APIs REST com FastAPI.
- Autenticação e segurança de aplicações.
- Modelagem e persistência de dados.
- Processamento e recuperação de informações.
- Bancos de dados vetoriais.
- Embeddings e busca semântica.
- Integração de modelos de linguagem.
- Arquitetura de aplicações backend.

## Autor

**Gabriel Luzio**

- GitHub: [@gabrielluzio](https://github.com/gabrielluzio)

---

*Projeto desenvolvido para fins de aprendizado e evolução prática em desenvolvimento backend e aplicações com Inteligência Artificial.*
