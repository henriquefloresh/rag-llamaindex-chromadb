import chromadb

from llama_index.core import (
    VectorStoreIndex,
    Settings,
)

from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding


# =========================================
# CONFIGURAR O LLM
# =========================================

Settings.llm = Ollama(
    model="llama3.2",
    request_timeout=120.0,
    context_window=2048
)


# =========================================
# CONFIGURAR EMBEDDINGS
# =========================================

Settings.embed_model = OllamaEmbedding(
    model_name="nomic-embed-text"
)


# =========================================
# ABRIR CHROMADB
# =========================================

db = chromadb.PersistentClient(
    path="./chroma_db"
)


# =========================================
# ABRIR COLEÇÃO EXISTENTE
# =========================================

collection = db.get_collection(
    name="empresa"
)


# =========================================
# CONECTAR CHROMADB AO LLAMAINDEX
# =========================================

vector_store = ChromaVectorStore(
    chroma_collection=collection
)


# =========================================
# CARREGAR ÍNDICE EXISTENTE
# =========================================

index = VectorStoreIndex.from_vector_store(
    vector_store=vector_store
)


# =========================================
# CRIAR SISTEMA DE CONSULTA
# =========================================

query_engine = index.as_query_engine(
    similarity_top_k=5
)


# =========================================
# INICIAR CHAT
# =========================================

print()
print("====================================")
print(" RAG LOCAL - LLAMAINDEX + CHROMADB")
print("====================================")
print()
print("Digite sua pergunta.")
print("Digite 'sair' para encerrar.")


while True:

    pergunta = input("\nPergunta: ")

    if pergunta.lower() in ["sair", "exit", "quit"]:
        print("\nPrograma encerrado.")
        break

    try:

        resposta = query_engine.query(pergunta)

        print("\nResposta:")
        print(resposta)

    except Exception as erro:

        print("\nOcorreu um erro:")
        print(erro)