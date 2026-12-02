import chromadb

client = chromadb.Client()
collection = client.create_collection(
    name="knowledge_base"
)

print(collection.name)
collection.add(
    documents=[
        "Python is a popular programming language.",
        "Machine learning allows computers to learn from data.",
        "SQL is used to manage relational databases.",
        "Exercise improves physical health.",
        "Deep learning uses neural networks."
    ],
    ids=["doc1", "doc2", "doc3", "doc4", "doc5"]
)

print("Total documents:", collection.count())
query = input("Enter your query: ")

results = collection.query(
    query_texts=[query],
    n_results=2
)

ids = results["ids"][0]
documents = results["documents"][0]
distances = results["distances"][0]

for i in range(len(ids)):
    print(f"Result {i + 1}:")
    print("ID:", ids[i])
    print("Document:", documents[i])
    print("Distance:", round(distances[i], 4))
    print()