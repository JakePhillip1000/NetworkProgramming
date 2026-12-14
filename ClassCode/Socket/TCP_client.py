from socket import *

serverName = "ServerName"
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))
sentence = input("Enter lowercase sentence: ")
clientSocket.send(sentence.encode())

modifiedSentence = clientSocket.recv(1024)
print(f"From server: {modifiedSentence.decode()}")
clientSocket.close()

