import csv
import shutil
import chromadb

from llama_index.core import (
    Document,
    StorageContext,
    VectorStoreIndex,
    Settings,
)

from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.ollama import OllamaEmbedding


print("Iniciando indexação...")


# =========================================
# CONFIGURAR EMBEDDINGS
# =========================================

Settings.embed_model = OllamaEmbedding(
    model_name="nomic-embed-text"
)


# =========================================
# APAGAR BANCO ANTIGO
# =========================================

shutil.rmtree("./chroma_db", ignore_errors=True)


# =========================================
# CRIAR NOVO CHROMADB
# =========================================

db = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = db.get_or_create_collection(
    name="empresa"
)

vector_store = ChromaVectorStore(
    chroma_collection=collection
)

storage_context = StorageContext.from_defaults(
    vector_store=vector_store
)


# =========================================
# TRANSFORMAR CADA LINHA EM UM DOCUMENTO
# =========================================

documents = []


def carregar_csv(caminho, tipo):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)

        for linha in leitor:

            if tipo == "cliente":
                texto = (
                    f"Cliente: {linha['nome']}. "
                    f"Cidade: {linha['cidade']}. "
                    f"Email: {linha['email']}."
                )

            elif tipo == "produto":
                texto = (
                    f"Produto: {linha['nome']}. "
                    f"Categoria: {linha['categoria']}. "
                    f"Preço: R$ {linha['preco']}."
                )

            elif tipo == "pedido":
                texto = (
                    f"Pedido do cliente {linha['cliente']}. "
                    f"Produto comprado: {linha['produto']}. "
                    f"Quantidade: {linha['quantidade']}."
                )

            documents.append(
                Document(
                    text=texto,
                    metadata={"tipo": tipo}
                )
            )


carregar_csv("./dados/clientes.csv", "cliente")
carregar_csv("./dados/produtos.csv", "produto")
carregar_csv("./dados/pedidos.csv", "pedido")


print(f"{len(documents)} registros carregados.")


# =========================================
# INDEXAR
# =========================================

print("Gerando embeddings...")

VectorStoreIndex.from_documents(
    documents,
    storage_context=storage_context
)


print()
print("==============================")
print("INDEXAÇÃO CONCLUÍDA!")
print("==============================")
print()
print("Banco ChromaDB recriado.")