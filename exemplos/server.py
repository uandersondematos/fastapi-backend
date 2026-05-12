import socket
#from http_client import client

server =  socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 9000)) 
server.listen()

try:
	while True:
		client, adress = server.accept()

		#requests
		data = client.recv(512).decode()
		print(f"{data=}")

		#response
		client.sendall(

			"HTPP/1.0 200 OK\r\n\r\n<html><body>Hello</body></html>\r\n".encode()

		)
		client.shutdown(socket.SHUT_WR)


except Exception:
	server.close()
