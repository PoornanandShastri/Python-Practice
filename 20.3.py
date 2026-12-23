import chromadb

client = chromadb.Client()

collection = client.create_collection(
    name="my_documents"
)

documents = [
    "Python is a programming language",
    "Machine learning uses data",
    "RAG combines retrieval and generation"
]

def process_documents(documents):
    vectors = [
        [0.12, 0.45, 0.78],
        [0.22, 0.55, 0.88],
        [0.32, 0.65, 0.98]
    ]

    for i, document in enumerate(documents):
        yield {
            "id": f"doc_{101 + i}",
            "text": document,
            "vector": vectors[i]
        }

for embedding in process_documents(documents):
    collection.add(
        ids=[embedding["id"]],
        embeddings=[embedding["vector"]],
        documents=[embedding["text"]]
    )

print("Total records:", collection.count())
print(collection.get())