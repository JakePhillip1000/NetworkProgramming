from socket import *

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)

print('Flag server is ready on port', serverPort)

while True:
    conn, addr = serverSocket.accept()
    print('Connection from', addr)

    try:
        data = conn.recv(1024)

        while data:
            conn.send(data.upper())
            data = conn.recv(1024)

        print('Client closed the connection (FIN)')

    except ConnectionResetError:
        print('Connection reset by client (RST)')

    conn.close()
