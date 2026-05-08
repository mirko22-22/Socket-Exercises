"""
UDP Client — Ping Pong (refactored educational example)

This client sends UDP datagrams containing "PING"
to a UDP server and waits for replies.

Unlike TCP:
    - no connection is established
    - packets may be lost
    - packets may arrive out of order

This version uses functions to improve organization.
"""

import socket
import time


HOST = "127.0.0.1"
PORT = 65433

BUFFER_SIZE = 1024

PING_COUNT = 5

TIMEOUT = 2.0


def create_udp_socket():

    """
    Create a UDP socket.

    SOCK_DGRAM:
        UDP protocol.

    UDP is:
        - connectionless
        - unreliable
        - unordered
    """

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Prevent recvfrom() from blocking forever.
    sock.settimeout(TIMEOUT)

    return sock


def send_ping(sock, ping_number):

    """
    Send one UDP datagram.

    sendto() requires:
        1. payload bytes
        2. destination address

    Because UDP has no persistent connection,
    the destination must be specified every time.
    """

    message = "PING"

    print(f"[Client] Send #{ping_number}: {message!r}")

    sock.sendto(message.encode("utf-8"), (HOST, PORT))


def receive_reply(sock):

    """
    Wait for one UDP reply datagram.

    recvfrom() returns:
        data:
            raw bytes received

        server_addr:
            sender address tuple
    """

    try:

        data, server_addr = sock.recvfrom(BUFFER_SIZE)

        reply = data.decode("utf-8")

        print(f"[Client] Reply from {server_addr}: {reply!r}")

    except socket.timeout:

        # UDP offers no delivery guarantee.
        print("[Client] Timeout — no reply received")


def close_socket(sock):

    """
    Close the UDP socket.

    Unlike TCP:
        no FIN/ACK exchange happens.

    The socket simply disappears locally.
    """

    print("\n[Client] Closing socket.")

    sock.close()


def main():

    sock = create_udp_socket()

    print(f"[Client] UDP socket ready for {HOST}:{PORT}\n")

    for i in range(1, PING_COUNT + 1):

        send_ping(sock, i)

        receive_reply(sock)

        time.sleep(0.5)

    close_socket(sock)


if __name__ == "__main__":
    main()