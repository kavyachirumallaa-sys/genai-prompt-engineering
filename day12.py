from pathlib import Path
from day10 import chunk_text
import chromadb

notes_folder = Path("notes")

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="study_notes"
)

for file in notes_folder.glob("*.txt"):
    text = file.read_text(encoding="utf-8")
    chunks = chunk_text(text, 20, 5)

    for i, chunk in enumerate(chunks):
        chunk_id = f"{file.stem}_{i}"

        collection.upsert(
            ids=[chunk_id],
            documents=[chunk],
            metadatas=[
                {"source": file.name, "chunk_index": i}
            ]
        )

    print(f"Indexed {file.name}: {len(chunks)} chunks")

print("Total indexed chunks:", collection.count())
query = input("\nEnter your question: ")

results = collection.query(
    query_texts=[query],
    n_results=3
)

ids = results["ids"][0]
documents = results["documents"][0]
distances = results["distances"][0]
metadatas = results["metadatas"][0]
for i in range(len(ids)):
    print(f"\nResult {i + 1}:")
    print("ID:", ids[i])
    print("Document:", documents[i])
    print("Distance:", round(distances[i], 4))
    print("Source:", metadatas[i]["source"])
    print("Chunk index:", metadatas[i]["chunk_index"])