import config

from retrieval.chunking import read_and_chunk
from retrieval.embeddings import EmbeddingModel
from retrieval.faiss_index import FaissIndexer
from utils.gpt_wrapper import set_openai_api_key
from utils.gpt_helper import chat


def main():
    set_openai_api_key()
    print("[*] Reading and chunking text...")
    chunks = read_and_chunk(
        config.TEXT_FILE,
        chunk_size=config.CHUNK_SIZE,
        overlap=config.OVERLAP
    )

    print("[*] Embedding chunks...")
    embedder = EmbeddingModel(model_name=config.EMBED_MODEL_NAME)
    embeddings = embedder.embed(chunks)

    print("[*] Building FAISS index...")
    indexer = FaissIndexer(embeddings)

    print("\nWelcome! How may I help you")
    print("Type 'exit' to quit.\n")
    
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
    ]

    while True:
        user_query = input("You: ").strip()
        if user_query.lower() == "exit":
            print("Goodbye!")
            break

        query_embedding = embedder.embed_query(user_query)
        indices = indexer.search(query_embedding, k=config.TOP_K)
        context = "\n\n".join([chunks[i] for i in indices])
        
        messages.append({"role": "user", "content": user_query})

        messages = chat(messages, context=context)

if __name__ == "__main__":
    main()