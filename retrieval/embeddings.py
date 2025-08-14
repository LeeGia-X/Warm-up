import config

from sentence_transformers import SentenceTransformer

class EmbeddingModel:
    def __init__(self, model_name=config.EMBED_MODEL_NAME):
        self.model = SentenceTransformer(model_name)
    
    def embed(self, texts):
        return self.model.encode(texts, convert_to_numpy=True, show_progress_bar=True)
    
    def embed_query(self, query):
        return self.model.encode([query], convert_to_numpy=True)