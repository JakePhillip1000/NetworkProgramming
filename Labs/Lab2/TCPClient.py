from socket import *

serverName = '127.0.0.1' # or the IP address of the server PC
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort)) # SYN -> SYN,ACK -> ACK
print('Local :', clientSocket.getsockname())
print('Remote:', clientSocket.getpeername())

sentence = input('Input lowercase sentence: ')
clientSocket.send(sentence.encode())
modifiedSentence = clientSocket.recv(1024)
print('From Server:', modifiedSentence.decode())

clientSocket.close()