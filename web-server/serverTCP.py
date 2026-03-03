from socket import *

#create socket and bind
serverPort = 12000 
serverSocket = socket(AF_INET, SOCK_STREAM) 
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to recieve')

#accept connection from the client and receive the HTTP request
while True: 
    connectionSocket, addr = serverSocket.accept()
    sentence = connectionSocket.recv(1024).decode() 

    #parse the HTTP request to extract the filename
    filename = sentence.split()[1]
    filename = filename[1:]

    try: 
        f = open(filename, 'r')
        content = f.read()

        response = 'HTTP/1.1 200 OK\r\n\r\n' + content # Create the HTTP response with the content of the requested file

    except FileNotFoundError:
        response = 'HTTP/1.1 404 NOT FOUND\r\n\r\nFILE NOT FOUND'


    print(f"Request for {filename} from {addr}")
    connectionSocket.send(response.encode())
    connectionSocket.close() 