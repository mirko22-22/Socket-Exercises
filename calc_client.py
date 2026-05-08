"""
TCP Calculator Client — Exercise 4

This client sends mathematical expressions to the server
and prints the computed results.

Example:
    Input:  2+2
    Output: 4
"""

import socket


# Server connection settings
HOST = "127.0.0.1"
PORT = 65440
BUFFER_SIZE = 1024


def main():

    # Create TCP socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Connect to the calculator server
    sock.connect((HOST, PORT))

    print("[Client] Connected to calculator server")
    print("Type expressions like: 2+2, 10*3, 100/4")
    print("Type 'exit' to close the program\n")

    while True:

        # Get user input
        expression = input("Expression > ")

        # Exit condition
        if expression.lower() == "exit":
            break

        # Send expression to server
        sock.sendall(expression.encode("utf-8"))

        # Receive result from server
        data = sock.recv(BUFFER_SIZE)

        result = data.decode("utf-8")

        print("Result:", result)

    # Close socket connection
    sock.close()

    print("[Client] Connection closed")


if __name__ == "__main__":
    main()