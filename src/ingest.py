import os
from langchain_community.document_loaders import PyMuPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from config import DATA_PATH, DB_PATH, OPENAI_EMBEDDING

def ingest():
    docs = []
    os.makedirs(DATA_PATH, exist_ok=True)

    for file in os.listdir(DATA_PATH):
        if file.lower().endswith(".pdf"):
            loader = PyMuPDFLoader(os.path.join(DATA_PATH, file))
            docs.extend(loader.load())

    # ✅ Recursive splitting (preserves semantic structure better than naive split)
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1500, chunk_overlap=200, separators=["\n\n", "\n", " ", ""]
    )
    chunks = splitter.split_documents(docs)

    # ✅ Embeddings
    embeddings = OpenAIEmbeddings(model=OPENAI_EMBEDDING)

    # ✅ Vector DB
    vectordb = Chroma.from_documents(chunks, embeddings, persist_directory=DB_PATH)
    vectordb.persist()
    print(f"✅ Ingested {len(chunks)} chunks into ChromaDB")

if __name__ == "__main__":
    ingest()
