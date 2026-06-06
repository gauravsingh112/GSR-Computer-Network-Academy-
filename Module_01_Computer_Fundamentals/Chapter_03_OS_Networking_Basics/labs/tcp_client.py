import socket

# 1. Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Connect to the server
server_address = ('127.0.0.1', 9000)
print(f"[Client] Connecting to {server_address}...")
client_socket.connect(server_address)

# Display local socket information allocated by the OS
local_ip, local_port = client_socket.getsockname()
print(f"[Client] Connected! Local port allocated: {local_port}")

try:
    # 3. Send message
    message = "Hello OS Networking Stack!"
    print(f"[Client] Sending: '{message}'")
    client_socket.sendall(message.encode('utf-8'))
    
    # 4. Receive response
    response = client_socket.recv(1024)
    print(f"[Client] Received from server: '{response.decode('utf-8')}'")
finally:
    # 5. Close connection
    print("[Client] Closing socket.")
    client_socket.close()
