import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 1025))

server.listen(1)
print("Working")

info, IP = server.accept()
print(f"до мене під'єднався клієнт")

decodedx = info.recv(1024).decode()
print(decodedx)
info.send("Вітаю!".encode())
info.close()
server.close()