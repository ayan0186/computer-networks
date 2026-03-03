from socket import * 
from time import time

# Define the IP address and port number for the UDP client
UDP_IP = 'localhost'
UDP_PORT = 5005
MESSAGE = 'Hello, World!'

#create socket for UDP communication
clientSocket = socket(AF_INET, SOCK_DGRAM)
clientSocket.settimeout(1) # Set a timeout of 1 second for receiving responses

# Send the message to the server 10 times
# calculate the round-trip time (RTT) for each message sent and received

for i in range(10):
   start_time = time() # Record the start time
   clientSocket.sendto(MESSAGE.encode(), (UDP_IP, UDP_PORT)) # Send the message to the server    
   try: 
      response, serverAddress = clientSocket.recvfrom(1024) # Wait for a response from the server
      end_time = time() # Record the end time
      rtt = end_time - start_time # Calculate the round-trip time
      print(f'Message: {MESSAGE}, RTT: {rtt:.6f} seconds')    
   except timeout:
      print(f'Message: {MESSAGE}, RTT: Request timed out')
# Close the client socket after sending all messages

clientSocket.close()

              