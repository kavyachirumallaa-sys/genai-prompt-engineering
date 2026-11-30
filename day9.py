from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")
sentences = [
    "Python is a popular programming language.",
    "Machine learning helps computers learn from data.",
    "Watching movies is my favorite hobby.",
    "Preparing for interviews helps you find employment.",
    "Regular exercise improves physical health.",
    "SQL is used to manage relational databases."
]
embeddings = model.encode(sentences)
query = input("Enter your search query: ")

query_embedding = model.encode([query])

scores = cosine_similarity(query_embedding, embeddings)

print(scores)
print("Shape:", scores.shape)

print(embeddings)
print("Shape:", embeddings.shape)
similarity = cosine_similarity(embeddings)

print("Similarity matrix:")
print(similarity)
print("S1 vs S2:", similarity[0][1])
print("S1 vs S3:", similarity[0][2])
print("S2 vs S3:", similarity[1][2])