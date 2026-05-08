"""
TCP Server — Ping Pong (refactored educational example)

This server waits for a TCP client connection.
When the client sends "PING",
the server replies with "PONG".

The code has been reorganized using functions
to improve readability and modularity.

Key TCP server steps:
    1. Create socket
    2. Bind socket to address and port
    3. Listen for incoming connections
    4. Accept a client connection
    5. Receive and send data
    6. Close sockets
"""

import socket


# IPv4 loopback address.
# Only accepts local connections from this computer.
HOST = "127.0.0.1"

# Port used by the server.
PORT = 65432

# Maximum number of bytes accepted per recv().
BUFFER_SIZE = 1024


def create_server_socket():

    """
    Create a TCP server socket.

    AF_INET:
        IPv4 addressing.

    SOCK_STREAM:
        TCP protocol.
    """

    return socket.socket(socket.AF_INET, socket.SOCK_STREAM)


def bind_server(server_sock):

    """
    Bind the socket to a specific address and port.

    bind():
        Associates the socket with a local endpoint.

    listen():
        Puts the socket into listening mode,
        allowing incoming TCP connections.
    """

    server_sock.bind((HOST, PORT))

    # Enable incoming connection queue.
    server_sock.listen()

    print(f"[Server] Listening on {HOST}:{PORT}")


def accept_client(server_sock):

    """
    Wait for a client connection.

    accept() blocks until a client connects.

    Returns:
        client_conn:
            New socket dedicated to this client.

        client_addr:
            Tuple containing:
                (ip_address, port)
    """

    client_conn, client_addr = server_sock.accept()

    print(f"[Server] Client connected: {client_addr}")

    return client_conn, client_addr


def handle_client(client_conn):

    """
    Handle communication with the connected client.

    The loop continues until the client disconnects.
    """

    while True:

        # Wait for incoming bytes from the client.
        data = client_conn.recv(BUFFER_SIZE)

        # Empty bytes object means:
        # client closed the connection.
        if not data:
            break

        # Decode bytes → string.
        message = data.decode("utf-8").strip()

        print(f"[Server] Received: {message!r}")

        # Decide the reply.
        if message == "PING":
            reply = "PONG"
        else:
            reply = "UNKNOWN"

        # Convert string → bytes and send it.
        client_conn.sendall(reply.encode("utf-8"))

        print(f"[Server] Sent: {reply!r}")


def close_server(client_conn, server_sock):

    """
    Close both sockets.

    client_conn:
        Dedicated client communication socket.

    server_sock:
        Main listening socket.
    """

    client_conn.close()

    server_sock.close()

    print("[Server] Closed.")


def main():

    # Create the server socket.
    server_sock = create_server_socket()

    # Bind address and enable listening.
    bind_server(server_sock)

    # Wait for one client.
    client_conn, client_addr = accept_client(server_sock)

    # Handle communication.
    handle_client(client_conn)

    # Close sockets.
    close_server(client_conn, server_sock)


if __name__ == "__main__":
    main()