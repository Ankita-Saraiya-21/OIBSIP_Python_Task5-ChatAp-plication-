import socket
import threading

# Store connected clients
clients = {}
addresses = {}

# Broadcast messages to all clients
def broadcast(message, sender=None):
    for client in clients.values():
        if client != sender:
            try:
                client.send(message)
            except:
                client.close()
                remove_client(client)

# Remove client if disconnected
def remove_client(client):
    for username, conn in list(clients.items()):
        if conn == client:
            del clients[username]

# Handle each client
def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            if message:
                broadcast(message, client)
            else:
                remove_client(client)
                break
        except:
            remove_client(client)
            break

# Main server
def start_server(host="127.0.0.1", port=5555):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen()
    print(f"Server started on {host}:{port}")

    while True:
        client, addr = server.accept()
        print(f"New connection from {addr}")
        # Receive username
        username = client.recv(1024).decode()
        clients[username] = client
        addresses[client] = addr
        print(f"Username: {username}")

        client.send("Connected to server!".encode())
        broadcast(f"{username} has joined the chat!".encode(), client)

        # Start client thread
        threading.Thread(target=handle_client, args=(client,)).start()

if __name__ == "__main__":
    start_server()
