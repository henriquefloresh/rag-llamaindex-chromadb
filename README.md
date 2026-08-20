# 🧠 RAG Local com LlamaIndex, ChromaDB e Ollama

Projeto desenvolvido para demonstrar a implementação de um sistema **RAG (Retrieval-Augmented Generation)** totalmente local utilizando Python, LlamaIndex, ChromaDB e Ollama.

O sistema utiliza arquivos CSV como fonte de conhecimento, transforma seus registros em embeddings e armazena os vetores de forma persistente no ChromaDB. Durante uma consulta, os dados mais relevantes são recuperados e enviados para um modelo de linguagem executado localmente pelo Ollama.

## 🚀 Tecnologias utilizadas

* Python
* LlamaIndex
* ChromaDB
* Ollama
* Llama 3.2
* Nomic Embed Text

## 📌 Arquitetura

O projeto segue o seguinte fluxo:

```text
Arquivos CSV
     ↓
LlamaIndex
     ↓
Nomic Embed Text
     ↓
Embeddings
     ↓
ChromaDB
     ↓
Busca semântica
     ↓
Contexto relevante
     ↓
Llama 3.2
     ↓
Resposta
```

O **Nomic Embed Text** é responsável pela criação dos embeddings, enquanto o **Llama 3.2** é utilizado para gerar as respostas a partir das informações recuperadas.

## 📂 Estrutura do projeto

```text
rag-llamaindex-chromadb/
│
├── dados/
│   ├── clientes.csv
│   ├── produtos.csv
│   └── pedidos.csv
│
├── indexar.py
├── consultar.py
├── requirements.txt
├── .gitignore
└── README.md
```

A pasta `chroma_db/` é criada automaticamente durante a indexação e não precisa ser armazenada no GitHub.

## 📊 Base de conhecimento

Para demonstração, o projeto utiliza três arquivos CSV.

### Clientes

Contém informações como:

* nome
* cidade
* e-mail

### Produtos

Contém informações como:

* nome do produto
* categoria
* preço

### Pedidos

Relaciona clientes aos produtos adquiridos e suas respectivas quantidades.

Cada registro dos arquivos CSV é transformado em um documento independente antes da geração dos embeddings. Isso facilita a recuperação de informações específicas durante as consultas.

## ⚙️ Pré-requisitos

Antes de executar o projeto, é necessário ter instalado:

* Python
* Ollama

O Ollama pode ser obtido em seu site oficial.

Após a instalação, os modelos necessários são:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

Para computadores com menos memória RAM, pode ser utilizado o modelo:

```bash
ollama pull llama3.2:1b
```

Nesse caso, altere também o modelo utilizado no `consultar.py`.

## 🔧 Instalação

Clone o repositório:

```bash
git clone SEU_LINK_DO_REPOSITORIO
```

Entre na pasta:

```bash
cd rag-llamaindex-chromadb
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

No Windows, ative com:

```bash
.venv\Scripts\activate
```

No Linux/macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## 🗄️ Criando o banco vetorial

Execute:

```bash
python indexar.py
```

O programa irá:

1. Ler os arquivos CSV.
2. Transformar cada registro em um documento.
3. Gerar embeddings utilizando `nomic-embed-text`.
4. Criar uma collection no ChromaDB.
5. Persistir os vetores localmente.

Após a execução será criada a pasta:

```text
chroma_db/
```

Essa pasta contém o banco vetorial persistente.

## 💬 Executando o RAG

Após realizar a indexação:

```bash
python consultar.py
```

O sistema ficará disponível para perguntas pelo terminal.

Exemplo:

```text
Pergunta: Quanto custa o tênis?

Resposta:
O tênis custa R$ 249,90.
```

Outro exemplo:

```text
Pergunta: Onde Carlos mora?

Resposta:
Carlos mora em Curitiba.
```

Para encerrar:

```text
sair
```

## 💾 Persistência com ChromaDB

Uma das principais características deste projeto é a utilização do **ChromaDB como banco vetorial persistente**.

Depois que os dados são indexados, não é necessário gerar todos os embeddings novamente a cada execução.

O fluxo passa a ser:

```text
indexar.py
     ↓
CSV → Embeddings → ChromaDB
```

E posteriormente:

```text
consultar.py
     ↓
Pergunta
     ↓
Busca no ChromaDB
     ↓
Contexto relevante
     ↓
LLM
     ↓
Resposta
```

Dessa maneira, é possível fechar o programa e posteriormente executar apenas:

```bash
python consultar.py
```

Os vetores previamente armazenados continuam disponíveis.

## 🔎 Como o RAG funciona?

Quando uma pergunta é realizada, ela também é convertida em uma representação vetorial.

O sistema procura no ChromaDB os documentos semanticamente mais próximos da pergunta.

Os documentos recuperados são utilizados como contexto para o modelo de linguagem.

Isso permite que o LLM responda utilizando informações presentes na base de conhecimento, em vez de depender exclusivamente do conhecimento original do modelo.

## 🎯 Objetivo do projeto

O objetivo é demonstrar conceitos fundamentais relacionados a:

* Retrieval-Augmented Generation (RAG)
* bancos de dados vetoriais
* embeddings
* busca semântica
* LLMs locais
* persistência de vetores
* integração entre LlamaIndex e ChromaDB

## 🔐 Execução local

O projeto utiliza Ollama para executar os modelos localmente.

Isso possibilita criar uma arquitetura de RAG sem depender obrigatoriamente de APIs externas para geração de embeddings ou respostas.

## 📚 Possíveis melhorias

Algumas evoluções possíveis:

* interface web com Streamlit ou Gradio;
* suporte a arquivos PDF;
* upload dinâmico de documentos;
* exibição das fontes utilizadas na resposta;
* filtros por metadata;
* diferentes collections no ChromaDB;
* histórico de conversas;
* API com FastAPI;
* utilização de outros modelos disponíveis no Ollama.

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais e de estudo.
