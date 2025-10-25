from socket import *

serverName = '10.189.243.3'
serverPort = 12000
BUFFER_SIZE = 2048

try:
    #UDP socket
    clientSocket = socket(AF_INET, SOCK_DGRAM)
    clientSocket.settimeout(5)
    print("UDP Echo Client started. Type 'quit' to exit.")
    while True:
        try:
            #manual quit
            message = input("Input lowercase sentence (or 'quit'): ")
            if message.lower() == 'quit':
                break
            #send message
            clientSocket.sendto(message.encode(), (serverName, serverPort))
            #wait for response
            try:
                modifiedMessage, serverAddress = clientSocket.recvfrom(BUFFER_SIZE)
                print("Server response:", modifiedMessage.decode())
            except timeout:
                print("Request timed out (no response from server).")
        except UnicodeEncodeError:
            print("Could not encode your input (invalid characters).")
        except Exception as e:
            print(f"Unexpected error while sending/receiving: {e}")
            continue

except KeyboardInterrupt:
    print("\nClient interrupted by user (Ctrl+C).")

finally:
    #close socket
    try:
        clientSocket.close()
    except:
        pass
    print("Client closed.")