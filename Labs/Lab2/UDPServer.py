from socket import *

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM) # UDP socket
serverSocket.bind(('', serverPort)) # '' = every interface
print('UDP server is ready on port', serverPort)

while True:
    message, clientAddress = serverSocket.recvfrom(2048) # (data, (ip, port))
    print('From', clientAddress, ':', message.decode())
    modifiedMessage = message.decode().upper()
    serverSocket.sendto(modifiedMessage.encode(), clientAddress)