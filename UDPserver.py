from socket import *
import time

SERVER_PORT = 12000
BUFFER_SIZE = 2048
CLIENT_TIMEOUT = 180

serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', SERVER_PORT))

print(f"UDP Echo Server listening on port {SERVER_PORT}...")

# Track active clients:
clients = {}

try:
    while True:
        # Use a short timeout so we can periodically check client timeouts
        serverSocket.settimeout(1.0)
        try:
            #receive message from client
            message, clientAddress = serverSocket.recvfrom(BUFFER_SIZE)
            decodedMessage = message.decode().strip()
            #last seen
            clients[clientAddress] = time.time()
            #send modified message
            modifiedMessage = decodedMessage.upper()
            serverSocket.sendto(modifiedMessage.encode(), clientAddress)
            print(f"Received from {clientAddress}: {decodedMessage} → Sent back: {modifiedMessage}")
        except timeout:
            pass
        #check for inactive clients
        now = time.time()
        for client, last_seen in list(clients.items()):
            if now - last_seen > CLIENT_TIMEOUT:
                print(f"Client {client} timed out (no data for {CLIENT_TIMEOUT} seconds).")
                del clients[client]

except KeyboardInterrupt:
    print("\nServer interrupted by user (Ctrl+C).")

finally:
    serverSocket.close()
    print("Server closed.")