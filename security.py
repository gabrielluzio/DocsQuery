from argon2 import PasswordHasher


senha_hash = PasswordHasher()

def gerar_hash(inserir_senha):
    hash = senha_hash.hash(inserir_senha)
    return hash


def verificar_hash(hash_salvo, inserir_senha):
    senha = senha_hash.verify(hash_salvo, inserir_senha)
    return senha