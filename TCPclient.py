from socket import *

serverName = '10.189.243.3'
serverPort = 12000
BUFFER_SIZE = 2048

try:
    #create TCP socket
    clientSocket = socket(AF_INET, SOCK_STREAM)
    #connect to server
    clientSocket.connect((serverName, serverPort))
    print(f"Connected to TCP Echo Server at {serverName}:{serverPort}")
    print("Type 'quit' to exit.")

    while True:
        try:
            #user input
            message = input("Input lowercase sentence (or 'quit'): ")
            if message.lower() == 'quit':
                break
            #send message
            clientSocket.send(message.encode())
            #server reply
            reply = clientSocket.recv(BUFFER_SIZE)
            if not reply:  # server closed connection
                print("Server closed the connection.")
                break
            print("Server response:", reply.decode())
        except UnicodeEncodeError:
            print("Could not encode your input (invalid characters).")
        except Exception as e:
            print(f"Unexpected error while sending/receiving: {e}")
            break

except ConnectionRefusedError:
    print("Could not connect to server (is it running?).")

except KeyboardInterrupt:
    print("\nClient interrupted by user (Ctrl+C).")

finally:
    #close socket
    try:
        clientSocket.close()
    except:
        pass
    print("Client closed.")