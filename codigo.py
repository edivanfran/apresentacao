MAX_TENTATIVAS = 10

def validar_login(usuario: str, tentativas: int) -> str:
    if tentativas > MAX_TENTATIVAS:
        return f"Acesso bloqueado para {usuario}. Limite excedido."
    return f"Acesso permitido para {usuario}."

if __name__ == "__main__":
    print(validar_login("edivan", 2))