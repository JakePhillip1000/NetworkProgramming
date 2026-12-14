from socket import *

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM) # TCP socket
serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1) # set before bind()
serverSocket.bind(('', serverPort))
serverSocket.listen(1) # welcoming socket
print('TCP server is ready on port', serverPort)

while True:
    connectionSocket, addr = serverSocket.accept() # 3-way handshake done
    print('Connection from', addr)
    sentence = connectionSocket.recv(1024).decode()
    capitalizedSentence = sentence.upper()
    connectionSocket.send(capitalizedSentence.encode())
    connectionSocket.close()