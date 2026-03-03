from socket import * 
import threading
import sys

def handle_client(clientSocket, addr):
    try: 
        #get the http request from client
        request = clientSocket.recv(1024).decode()

        if not request:
            print(f'No data received from {addr}. Closing connection.')
            clientSocket.close()
            return
        
        first_line = request.split('\n')[0] # Extract the first line of the HTTP request
        url = first_line.split(' ')[1]  # Extract the URL from the first line of the HTTP request
        url = url.replace('http://', '') # Remove the 'http://' prefix from the URL

        if '/' in url: 
            host = url.split('/')[0] # Extract the host from the URL
            path = '/' + url.split('/')[1] # Extract the path from the URL
        else: 
            host = url
            path = '/'
            print(f'URL requested by {addr}: {host}')
        #open a new socket to connect to the web server
        webSocket = socket(AF_INET, SOCK_STREAM)
        webSocket.connect((host, 80)) # Connect to the web server on port
        forward_request = f'GET {path} HTTP/1.0\r\nHost: {host}\r\n\r\n'
        webSocket.send(forward_request.encode())

        #send and receive data from the web server and forward it to the client
        while True: 
            response = webSocket.recv(4096) 
            if not response: 
                print(f'No response received from web server for {addr}. Closing connection.')
                break
            clientSocket.send(response) # Forward the response from the web server to the client

    except Exception as e:
        print(f'Error handling client {addr}: {e}')
    finally: 
        clientSocket.close() 
        if 'webSocket' in locals():
            webSocket.close()


def main():
    #create socket and bind
    proxy_IP = 'localhost' 
    proxy_PORT = 8888

    try:
        proxySocket = socket(AF_INET, SOCK_STREAM)
        proxySocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1) # Set socket options to allow reuse of the address
        proxySocket.bind((proxy_IP, proxy_PORT))
        proxySocket.listen(5) # Listen for incoming connections from clients
        print('Proxy server is ready to receive')

        # Function to handle client connections
        while True:
            try:
                clientSocket, addr = proxySocket.accept() #wait to accept a connection from a client
                print(f'Connection accepted from {addr}')

                #create thread
                client_thread = threading.Thread(target=handle_client, args=(clientSocket, addr))
                client_thread.start()
            except Exception as e:
                proxySocket.close()
                sys.exit(0)
    except Exception as e:
        print(f'Error: {e}')
        sys.exit(0)

main()