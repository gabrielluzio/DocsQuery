from sentence_transformers import SentenceTransformer
from chunks import chunks_por_usuario

modelo_embedding = SentenceTransformer("Qwen/Qwen3-Embedding-0.6B") # modelo de embedding 

def gerar_embedding(usuario_id: int, query, top_k: int = 3):
    documents = chunks_por_usuario.get(usuario_id)

    if not documents:
        return []   # esse usuário ainda não tem chunks

    pergunta_embedding = modelo_embedding.encode_query(query)
    chunks_embedding = modelo_embedding.encode_document(documents)

    scores = modelo_embedding.similarity(pergunta_embedding, chunks_embedding)[0]

    return [documents[int(i)] for i in scores.argsort(descending=True)[:top_k]]