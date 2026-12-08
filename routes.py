from fastapi import APIRouter
from schemas import cadastro, login, pergunta_pydantic
from fastapi import Depends
from sqlalchemy.orm import Session
from database import get_db
from models import usuarios
from security import gerar_hash, verificar_hash
from fastapi import HTTPException
from argon2.exceptions import VerifyMismatchError
from jwt_handler import gerar_token
from service_ia import analisar
from dependencies import obter_usuario_id
from chunks import chunks_por_usuario
from sentence_transformers import SentenceTransformer
from embedding  import gerar_embeddings_pergunta





Router = APIRouter(prefix = "/auth", tags = ["/auth"]) 

#rota de cadastro.
@Router.post("/cadastr")
def rota_cadastro(pycadastro: cadastro, db: Session = Depends(get_db)):
     cadastro_usuario = usuarios(
          nome = pycadastro.nome,
          email = pycadastro.email,
          senha = gerar_hash(pycadastro.senha)
     )

     usuario= db.query(usuarios).filter(pycadastro.email == pycadastro.email).first()
     if usuario:
           raise HTTPException(
        status_code=409,
        detail="Este e-mail já está cadastrado."
    )
     
     db.add(cadastro_usuario) 
     db.commit()
     return{"mensagem": "usuario cadastrado. "}
   

#rota de login.
@Router.post("/login")
def rota_login(pylogin: login, db: Session = Depends(get_db)):
     usuario= db.query(usuarios).filter_by(email=pylogin.email).first()

     if usuario is None:
          raise HTTPException(
        status_code=401,
        detail="E-mail ou senha inválidos"
    )
     try:
        senha_valida = verificar_hash(
            usuario.senha,
            pylogin.senha
        )
         
     except VerifyMismatchError:
        raise HTTPException(
            status_code=401,
            detail="E-mail ou senha inválidos"
        )

     if not senha_valida:
          raise HTTPException(
          status_code=401,
          detail="E-mail ou senha inválidos"
     )

     token = gerar_token(usuario.id)
     return {
     "access_token": token,
     "token_type": "bearer"
     }



@Router.post("/pergunta_usuario")
def funcao_pergunta(pergunta_local:pergunta_pydantic,   usuario_id: int = Depends(obter_usuario_id)):
     """funçao para enviar a pergunta do usuario para o gemini."""

     chunks = chunks_por_usuario.get(usuario_id)
     if not chunks: # identifica se existe um chunks, caso não, retorna um erro
         raise HTTPException(status_code=404, detail="Envie um PDF antes de fazer perguntas.")
     
     pergunta_final = pergunta_local.parametro_pergunta
     analise_do_gemini = analisar(chunks, pergunta_final)#retorno para o gemini

     funcao_embeddings_da_pergunta =  gerar_embeddings_pergunta(pergunta_final) # chamada de função para gerar embeddings das perguntas

     return analise_do_gemini, funcao_embeddings_da_pergunta.tolist() 