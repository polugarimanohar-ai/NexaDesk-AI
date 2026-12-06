from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .retriever import get_vector_store

BASE = Path(__file__).resolve().parents[2] / "knowledge_base"

def main():
    docs = DirectoryLoader(
        str(BASE), glob="**/*.txt", loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"}, show_progress=True
    ).load()
    if not docs:
        print("No .txt documents found in backend/knowledge_base")
        return
    chunks = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=120).split_documents(docs)
    get_vector_store().add_documents(chunks)
    print(f"Indexed {len(chunks)} chunks from {len(docs)} documents.")

if __name__ == "__main__":
    main()
