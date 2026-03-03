from socket import * 
import ssl, base64

#gmail smtp server address and port
smtp_server = 'smtp.gmail.com'
smtp_port = 587

#email content 
subject = 'Python SMTP Client Test' 
body = 'This is a test email sent by a python script using SMTP protocol by Ayan Huda' 

#create socket and connect to the SMTP server
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((smtp_server, smtp_port))

response = clientSocket.recv(1024).decode()
print(response)

def send_command(sock, command):
    sock.send((command + '\r\n').encode()) # Send the command to the server
    response = sock.recv(1024).decode() # Receive the response from the server
    print(response)
    return response #print and recieve the response from the server

send_command(clientSocket, 'EHLO localhost') # Send EHLO command to the server

sender_email = input('Enter your email address: ') # Prompt the user to enter their email address
recipient_email = input('Enter recipient email address: ') # Prompt the user to enter the recipient
password = input('Enter your email password: ') # Prompt the user to enter their email password

send_command(clientSocket, 'STARTTLS') # Send STARTTLS command to the server to initiate a secure connection
content = ssl.create_default_context()
clientSocket = content.wrap_socket(clientSocket, server_hostname=smtp_server) # Wrap the socket with SSL for secure communication
send_command(clientSocket, 'EHLO localhost') # Send EHLO command again after establishing a secure connection
send_command(clientSocket, 'AUTH LOGIN') # Send AUTH LOGIN command to the server to start the authentication process

#send email
send_command(clientSocket, base64.b64encode(sender_email.encode()).decode()) # Send the sender email in base64 format
send_command(clientSocket, base64.b64encode(password.encode()).decode()) # Send the password
send_command(clientSocket, f'MAIL FROM:<{sender_email}>') # Send MAIL FROM command with the sender email
send_command(clientSocket, f'RCPT TO:<{recipient_email}>') # Send
send_command(clientSocket, 'DATA') # Send DATA command to indicate the start of the email content

email_content = f'Subject: {subject}\r\n\r\n{body}\r\n.' # Format the email content with subject and body
send_command(clientSocket, email_content) # Send the email content to the server
send_command(clientSocket, 'QUIT') # Send QUIT command to the server to end the
clientSocket.close() # Close the socket connection



