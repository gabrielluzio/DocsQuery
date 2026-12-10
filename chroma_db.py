# criar uma coleção 
import chromadb

"""
função para fazer permanencia de vetores no chroma
"""
def funcao_chroma(id:list[str] , chunks:list[str], embeddings_armazenados):

    chromaclient = chromadb.PersistentClient() #criando um cliente chroma 
    colletion = chromaclient.get_or_create_collection(name = "documents")# armazenando coleçao na variavl colletion 

    """permanencia de dados"""
    colletion.add(
        ids = id,
        documents = chunks,
        embeddings = embeddings_armazenados,
        metadatas = [{"line": line} for line in range(len(chunks))]
    )



"""
Função para fazer a busca semantica dos embeddings. 
"""
def busca_semantica(embeddings_armazenados):

    chromaclient = chromadb.PersistentClient() #criando um cliente chroma
    colletion = chromaclient.get_or_create_collection(name = "documents")# armazenando coleçao na variavl colletion 

    """fazendo consulta semantica com os embeddings"""
    resultado_colletion = colletion.query(
        query_embeddings = embeddings_armazenados,
        n_results = 5 # para receber os 5 chunks mais semanticos
    )

    return resultado_colletion["documents"][0] #retornando uma lista de texto na primeira consulta semantica