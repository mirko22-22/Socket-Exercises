"""
TCP Calculator Server — Exercise 4

This server implements a simple custom protocol:
it receives mathematical expressions from a client,
evaluates them, and sends back the result.

Example:
    Client → "2+2"
    Server → "4"

This demonstrates:
    - TCP communication
    - request/response pattern
    - basic protocol design
"""

import socket


# Server configuration
HOST = "127.0.0.1"   # localhost (only local connections allowed)
PORT = 65440         # port used for the calculator service
BUFFER_SIZE = 1024    # max number of bytes per message


def create_server_socket():
    """
    Create a TCP server socket.

    AF_INET:
        IPv4 addressing

    SOCK_STREAM:
        TCP protocol (reliable, connection-oriented)
    """
    server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Allows fast restart of the server without "Address already in use"
    server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    return server_sock


def bind_and_listen(server_sock):
    """
    Bind the socket to an address and start listening for connections.
    """
    server_sock.bind((HOST, PORT))
    server_sock.listen()

    print(f"[Server] Calculator running on {HOST}:{PORT}")


def manage_client(conn, addr):
    """
    Manage communication with a single connected client.

    This function:
        - receives expressions
        - evaluates them
        - sends results back
    """

    print(f"[Server] Client connected: {addr}")

    while True:

        # Receive data from client
        data = conn.recv(BUFFER_SIZE)

        # If no data is received, the client disconnected
        if not data:
            print(f"[Server] Client {addr} disconnected")
            break

        # Decode bytes into string
        expression = data.decode("utf-8").strip()

        print(f"[Server] Received expression: {expression}")

        # Evaluate the mathematical expression safely
        try:
            # WARNING: eval is used only for educational purposes here
            result = str(eval(expression))
        except Exception:
            result = "Error"

        # Send result back to client
        conn.sendall(result.encode("utf-8"))

        print(f"[Server] Sent result: {result}")

    # Close client connection
    conn.close()


def main():

    server_sock = create_server_socket()

    bind_and_listen(server_sock)

    # Server loop: accepts multiple clients sequentially
    while True:

        conn, addr = server_sock.accept()

        manage_client(conn, addr)


if __name__ == "__main__":
    main()