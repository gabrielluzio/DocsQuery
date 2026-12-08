import re
#from sentence_transformers import SentenceTransformer

chunks_por_usuario: dict[int, list[str]] = {} #dicionario para fazer armazenamento temporario dos chunks

def criar_chunks(texto, tamanho_maximo=150, overlap=30):
    # tratamento de erros
    if tamanho_maximo <= 0:
        raise ValueError("o tamanho deve ser positivo. ")
    
    if overlap <= 0 or overlap >= tamanho_maximo:
        raise ValueError("overlap invalido. ")


    # divide o texto em frases com re. 
    divisao_texto = re.split(r'(?<=[.!?])\s+',texto.strip())


    lista_chunks = []
    chunk_atual = ""

    # percorre cada texto dividido do chunk
    for texto_divido in divisao_texto:
        if len(chunk_atual) + len(texto_divido) +1 <= tamanho_maximo: #verifica se o chunck cabe dentro do limite permitido
            if chunk_atual: #se couber, verifica se o chunck ja tem conteudo
                chunk_atual += " " #se tiver conteudo, adiciona um espaço para separar as frases

            chunk_atual +=  texto_divido #adiciona nova frase no chunck

        else:
            #se nao, salva o chunk anterior 
            if chunk_atual:
                lista_chunks.append(chunk_atual)

            #adcionar overlap, pega o final do chunk atual para reutilizar no proximo chunk, implementaçao de overlap
            criar_overlap = chunk_atual[-overlap:] if overlap else texto_divido

            #inicia o proximo chunk, faz uma transiçao entre um chunk e o proximo usando overlap
            chunk_atual = criar_overlap + " " + texto_divido if criar_overlap else texto_divido


            #tratamento para frases maiores que o limite
            while len(chunk_atual) > tamanho_maximo:
                lista_chunks.append(chunk_atual[:tamanho_maximo])

                chunk_atual = chunk_atual [
                    tamanho_maximo - overlap:
                ]

    #salva o ultimo chunk
    if chunk_atual:
        lista_chunks.append(chunk_atual)
    return lista_chunks



'''def gerar_embedding(chunks):
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    setences = chunks

    embeddings = model.encode(setences)

    #similarities = model.similarity(embeddings)

    for index, setence in enumerate(setences):
        print(f"{index} = {setence}")
    return embeddings
                

chunks_embedding = gerar_embedding(chunks)'''