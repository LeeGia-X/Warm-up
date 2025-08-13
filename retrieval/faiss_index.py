import faiss
import config

class FaissIndexer:
    def __init__(self, embeddings):
        self.embedding_dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(self.embedding_dim)
        self.index.add(embeddings)
    
    def search(self, query_embedding, k=config.TOP_K):
        distances, indices = self.index.search(query_embedding, k)
        return indices[0]