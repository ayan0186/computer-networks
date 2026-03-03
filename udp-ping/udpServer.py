from socket import * 

UDP_IP = 'localhost' 
UDP_PORT = 5005
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind((UDP_IP, UDP_PORT))

print('UDP server is ready to recieve')

while True: 
    message, clientSocket = serverSocket.recvfrom(1024)
    print('Message received: ' + message.decode())
    serverSocket.sendto(message, clientSocket)


