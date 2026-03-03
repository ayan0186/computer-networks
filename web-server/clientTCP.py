from socket import * 

#create socket and connect
clientPort = 12000
clientSocket = socket(AF_INET, SOCK_STREAM)

clientSocket.connect(('localhost', clientPort))

#send HTTP request to the server
request = 'GET /index.html HTTP/1.1\r\n\r\n' 
#sendall() is used to ensure that all data is sent to the server, even if the data is larger than the buffer size
clientSocket.sendall(request.encode())

response = clientSocket.recv(1096)

print(f"Response from server: {response.decode()}")

clientSocket.close() 