import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = 'localhost'
port = 12345

server_socket.bind((host, port))


server_socket.listen(5)
print("Server is listening...")

while True:
    
    client_socket, address = server_socket.accept()
    print("Connected:", address)

    data = client_socket.recv(1024).decode()
    print("Received:", data)

    
    response = "Hello from Server!"
    client_socket.send(response.encode())

    
    client_socket.close()