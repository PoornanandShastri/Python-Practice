# Imagine you have 1 million documents that need embedding generation.
# Instead of creating a second list containing all processed documents:
# The for loop repeatedly calls the function for every embedding produced by the generator.
# The loop waits for each embedding, saves it, and then requests the next one.

#     There are three separate operations:
#     1. yield embedding → Produces one embedding.
#     2. for embedding in ... → Retrieves each embedding.
#     3. save_embedding(embedding) → Persists that embedding to storage.
   
import json

documents = ["Document A", "Document B", "Document C"]

def generate_embedding(document):
    # Dummy embedding for learning
    return {
        "document": document,
        "embedding": [0.1, 0.2, 0.3]
    }

def process_documents(documents):
    for document in documents:
        embedding = generate_embedding(document)
        yield embedding

def save_embedding(embedding):
    with open("embeddings.jsonl", "a", encoding="utf-8") as file:
        json.dump(embedding, file)
        file.write("\n")

for embedding in process_documents(documents):
    save_embedding(embedding)

print("All embeddings saved!")