from socket import *

serverPort = 12000 
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to recieve')
while True: 
    connectionSocket, addr = serverSocket.accept()
    sentence = connectionSocket.recv(1024).decode() 

    filename = sentence.split()[1]
    filename = filename[1:]

    try: 
        f = open(filename, 'r')
        content = f.read()

        response = 'HTTP/1.1 200 OK\r\n\r\n' + content

    except FileNotFoundError:
        response = 'HTTP/1.1 404 NOT FOUND\r\n\r\nFILE NOT FOUND'


connectionSocket.send(response.encode())
connectionSocket.close() 