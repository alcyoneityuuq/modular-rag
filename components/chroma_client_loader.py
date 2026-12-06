import chromadb
from pathlib import Path

def get_col():
    db_path = Path(__file__).parent.parent / "db"
    chroma_client = chromadb.PersistentClient(path=str(db_path))
    return chroma_client.get_or_create_collection("documents")
