import socket

# 1. Create an IPv4, TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Enable SO_REUSEADDR to avoid "Address already in use" errors during restarts
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# 2. Bind the socket to a port on all available interfaces
server_socket.bind(('0.0.0.0', 9000))

# 3. Listen for connections (backlog of 5)
server_socket.listen(5)
print("[Server] Listening on port 9000...")

try:
    while True:
        # 4. Accept an incoming connection (blocking call)
        client_socket, client_address = server_socket.accept()
        print(f"[Server] Accepted connection from {client_address}")
        
        try:
            while True:
                # 5. Receive up to 1024 bytes
                data = client_socket.recv(1024)
                if not data:
                    print(f"[Server] Client {client_address} closed connection.")
                    break
                
                print(f"[Server] Received: {data.decode('utf-8')}")
                
                # 6. Echo the data back
                client_socket.sendall(b"ECHO: " + data)
        except ConnectionResetError:
            print(f"[Server] Client {client_address} reset the connection.")
        finally:
            # 7. Close the active client connection socket
            client_socket.close()
except KeyboardInterrupt:
    print("\n[Server] Shutting down.")
finally:
    # 8. Close the listening socket
    server_socket.close()
