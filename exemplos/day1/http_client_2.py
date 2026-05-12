import socket

def buscar_pagina(host, caminho):
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((host, 80))
        
        # Requisição HTTP/1.0 com cabeçalho Host
        requisicao = f"GET {caminho} HTTP/1.0\r\nHost: {host}\r\n\r\n"
        cliente.send(requisicao.encode())
        
        # Receber resposta completa
        resposta = b''
        while True:
            dados = cliente.recv(4096)
            if not dados:
                break
            resposta += dados
        
        return resposta.decode('utf-8', errors='replace')
    
    except Exception as e:
        return f"Erro: {e}"
    finally:
        cliente.close()

# Usando a função
print(buscar_pagina('example.com', '/index.html'))