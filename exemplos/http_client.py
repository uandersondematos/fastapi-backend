import socket
import requests

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('localhost', 9000))

# request
cmd = "GET http://localhost/index.html HTTP/1.0\r\n\r\n".encode()
client.send(cmd)

# response
while True:
    data = client.recv(512)
    if len(data) < 1:
        break
    print(data.decode(), end='')


client.close()

# rodar num servidor do python no terminal: python -m http.server --directory . (rode isso aqui) 