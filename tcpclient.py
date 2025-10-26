import socket

ESP_IP = "10.16.1.19"  # Replace with the ESP's IP address
ESP_PORT = 12345        # Port number defined in ESP code

# Create a socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    # Connect to the ESP server
    client_socket.connect((ESP_IP, ESP_PORT))
    print("Connected to ESP!")

    # Send a message to the ESP
    message = "Hello, ESP!\n"
    client_socket.sendall(message.encode())
    print(f"Sent: {message.strip()}")

    # Receive and print the response
    response = client_socket.recv(1024).decode()
    print(f"Received: {response.strip()}")
except Exception as e:
    print(f"Error: {e}")
finally:
    client_socket.close()
    print("Connection closed.")
