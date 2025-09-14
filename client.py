import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 1025))

client.send("Привіт сервер, я дід і мені 14 років".encode())
clients_answer = client.recv(1024).decode()
print(clients_answer)