"""
UDP Server — Ping Pong (refactored educational example)

This server listens for incoming UDP datagrams.

For every received "PING",
the server replies with "PONG".

Unlike TCP:
    - there is no connection establishment
    - there is no listen() or accept()
    - each datagram is independent
"""

import socket


HOST = "127.0.0.1"
PORT = 65433

BUFFER_SIZE = 1024


def create_udp_socket():

    """
    Create a UDP socket.

    SOCK_DGRAM:
        UDP protocol.
    """

    return socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


def bind_server(sock):

    """
    Bind the UDP socket to the local address and port.

    Unlike TCP:
        no listen() call is required.
    """

    sock.bind((HOST, PORT))

    print(f"[Server] Listening on {HOST}:{PORT}")

    print("[Server] Press Ctrl+C to stop.\n")


def receive_datagram(sock):

    """
    Wait for one UDP datagram.

    recvfrom() returns:
        data:
            received payload bytes

        client_addr:
            sender address tuple
    """

    data, client_addr = sock.recvfrom(BUFFER_SIZE)

    message = data.decode("utf-8").strip()

    return message, client_addr


def process_message(message):

    """
    Decide the server response
    based on the received message.
    """

    if message == "PING":
        return "PONG"

    return f"Unknown: {message!r}"


def send_reply(sock, reply, client_addr):

    """
    Send one UDP datagram reply.

    sendto() requires the destination address
    because UDP sockets are connectionless.
    """

    sock.sendto(reply.encode("utf-8"), client_addr)

    print(f"[Server] Sent {reply!r} to {client_addr}\n")


def main():

    #Define counter variable.
    counter = 0
    # Create the UDP socket.
    sock = create_udp_socket()

    # Bind address and port.
    bind_server(sock)

    # Infinite receive loop.
    while True:

        # Receive one datagram.
        message, client_addr = receive_datagram(sock)

        print(f"[Server] Received {message!r} from {client_addr}")

        # Incrementing counter.
        if message == "PING":
            counter += 1

        # Generate reply.
        reply = process_message(message)

        # Send response.
        send_reply(sock, reply, client_addr)

        # Write message counter
        print ("\nPING received: ", counter, "\n")


if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\n[Server] Stopped.")