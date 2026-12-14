from socket import *

serverName = '127.0.0.1' # or the IP address of the server PC
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_DGRAM)
clientSocket.settimeout(2.0) # UDP has no ACK: do not wait forever
message = input('Input lowercase sentence: ')
clientSocket.sendto(message.encode(), (serverName, serverPort))
print('Client socket:', clientSocket.getsockname()) # port chosen by the OS

try:
    modifiedMessage, serverAddress = clientSocket.recvfrom(2048)
    print('From', serverAddress, ':', modifiedMessage.decode())
except timeout:
    print('No reply: datagram lost or server not running')
except OSError as e: # e.g. ICMP port unreachable (Windows)
    print('Error:', e)
    clientSocket.close()