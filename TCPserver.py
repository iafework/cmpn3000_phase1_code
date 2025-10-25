from socket import *

SERVER_PORT = 12000
BUFFER_SIZE = 2048

serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', SERVER_PORT))
serverSocket.listen()

print(f"TCP Echo Server listening on port {SERVER_PORT}...")

try:
    while True:
        #accept new connection
        connectionSocket, clientAddress = serverSocket.accept()
        print(f"Connection established with {clientAddress}")
        try:
            while True:
                #receive data
                message = connectionSocket.recv(BUFFER_SIZE)
                if not message:  # client closed connection
                    print(f"Client {clientAddress} disconnected.")
                    break
                decodedMessage = message.decode()
                #handle shutdown
                if decodedMessage.lower() == "quit":
                    print("Shutdown command received. Closing server...")
                    connectionSocket.close()
                    raise SystemExit
                #send back modified message
                modifiedMessage = decodedMessage.upper()
                connectionSocket.send(modifiedMessage.encode())
                print(f"Received from {clientAddress}: {decodedMessage} → Sent back: {modifiedMessage}")
        except UnicodeDecodeError:
            print(f"Received non-text data from {clientAddress}, ignoring...")
        except Exception as e:
            print(f"Unexpected error with client {clientAddress}: {e}")
        finally:
            #close socket
            connectionSocket.close()
            print("Connection socket has closed.")
            

finally:
    #close socket
    serverSocket.close()
    print("Server socket closed.")