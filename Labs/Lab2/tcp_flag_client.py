import struct
import sys
from socket import *

serverName = '127.0.0.1'
serverPort = 12000

mode = sys.argv[1] if len(sys.argv) > 1 else 'normal'

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

clientSocket.send(b'hello tcp')
print('From Server:', clientSocket.recv(1024).decode())

if mode == 'reset':
    clientSocket.setsockopt(
        SOL_SOCKET, SO_LINGER, struct.pack('hh', 1, 0)
    )

clientSocket.close()

print('Closed with', 'RST' if mode == 'reset' else 'FIN')
