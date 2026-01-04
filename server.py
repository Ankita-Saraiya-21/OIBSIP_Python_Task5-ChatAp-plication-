import socket
import threading

def handle_client(conn, addr):
    print(f"Connected by {addr}")

    while True:
        try:
            message = conn.recv(1024).decode()
            if not message:
                break
            print(f"Client: {message}")
        except:
            break

    conn.close()
    print("Client disconnected.")

# Create server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5000))   # Server runs on localhost:5000
server.listen()

print("Server is running... Waiting for connection...")

conn, addr = server.accept()
threading.Thread(target=handle_client, args=(conn, addr)).start()

# Send messages to client
while True:
    msg = input("")
    conn.send(msg.encode())
