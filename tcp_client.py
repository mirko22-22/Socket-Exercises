"""
TCP Client — Ping Pong (refactored educational example)

This client connects to a TCP server and sends the message "PING"
five times. For every message sent, the server replies with "PONG".

The goal of this version is to keep the exact same behaviour
while improving the code structure using functions.

Key TCP client steps:
    1. Create the socket
    2. Connect to the server
    3. Send data
    4. Receive data
    5. Close the connection
"""

import socket
import time


# Address of the server we want to connect to.
# 127.0.0.1 is the IPv4 loopback address ("this same computer").
HOST = "127.0.0.1"

# Port the server is listening on.
# The client MUST use the same port as the server.
PORT = 65432

# Maximum number of bytes we are willing to receive at once.
BUFFER_SIZE = 1024

# Number of ping messages to send.
PING_COUNT = 5


def create_client_socket():

    """
    Create a TCP socket.

    AF_INET:
        Use IPv4 addresses.

    SOCK_STREAM:
        Use TCP:
            - connection-oriented
            - reliable
            - ordered
    """

    return socket.socket(socket.AF_INET, socket.SOCK_STREAM)


def connect_to_server(sock):

    """
    Connect the socket to the server.

    This starts the TCP three-way handshake:

        1. Client sends SYN
        2. Server replies SYN-ACK
        3. Client sends ACK

    After connect() completes successfully,
    the TCP connection is fully established.
    """

    sock.connect((HOST, PORT))

    print(f"[Client] Connected to {HOST}:{PORT}")


def send_ping(sock, ping_number):

    """
    Send one PING message to the server.

    sendall() is used instead of send()
    because sendall() guarantees that all bytes
    are transmitted before returning.
    """

    message = "PING"

    print(f"\n[Client] Send #{ping_number}: {message!r}")

    # Convert Python string → raw bytes using UTF-8 encoding.
    sock.sendall(message.encode("utf-8"))


def receive_reply(sock):

    """
    Wait for the server reply.

    recv() blocks until data arrives.

    BUFFER_SIZE specifies the maximum amount
    of bytes to read from the socket.
    """

    data = sock.recv(BUFFER_SIZE)

    # Convert received bytes back to a Python string.
    reply = data.decode("utf-8")

    print(f"[Client] Reply: {reply!r}")


def close_connection(sock):

    """
    Close the TCP connection.

    Closing a TCP socket sends a FIN packet
    to the remote side to indicate that we
    are done communicating.

    The operating system also releases the
    resources associated with the socket.
    """

    print("\n[Client] Closing connection.")

    sock.close()


def main():

    # Create the TCP socket.
    client_sock = create_client_socket()

    # Connect to the server.
    connect_to_server(client_sock)

    # Send multiple ping messages.
    for i in range(1, PING_COUNT + 1):

        send_ping(client_sock, i)

        receive_reply(client_sock)

        # Pause briefly so the output is easier to read.
        time.sleep(0.5)

    # Close the connection cleanly.
    close_connection(client_sock)


# Execute main() only if this file is run directly.
if __name__ == "__main__":
    main()