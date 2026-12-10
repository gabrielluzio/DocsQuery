from sentence_transformers import SentenceTransformer
from chroma_db import funcao_chroma, busca_semantica


"""
função para carregar o modelo de embedding, para ser reutilizado nas funções uqe vão gerar embeddings
"""
def carregar_modelo_embedding():
     model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2") #modelo
     return model
modelo_de_embedding = carregar_modelo_embedding() # instanciando a função que carrega o modelo em uma variavel 


"""
função para gerar embeddings dos chunks. 
"""
def gerar_embeddings_chunks(chunks):
    model = modelo_de_embedding
    sentences = chunks
    embeddings1 = model.encode(sentences)
    return embeddings1
    #return funcao_chroma(embeddings1)


"""
função para gerar embeddings da pergunta. 
"""
def gerar_embeddings_pergunta(pergunta):
    model = modelo_de_embedding
    sentences = pergunta
    embeddings1 = model.encode_query(sentences)
    return busca_semantica(embeddings1)
