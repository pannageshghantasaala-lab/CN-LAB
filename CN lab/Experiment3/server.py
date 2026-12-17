
import socket

# Create UDP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Server address
HOST = "127.0.0.1"
PORT = 12345

server_socket.bind((HOST, PORT))

print("UDP Server Started")
print("Waiting for messages...")

while True:
    message, client_address = server_socket.recvfrom(1024)

    message = message.decode()
    print("Client:", message)

    response = "Hello Client! Message received: " + message

    server_socket.sendto(
        response.encode(),
        client_address
    )
