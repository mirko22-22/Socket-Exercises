"""
UDP Client — Exercise 3 (Unreliable Channel Simulation)
In the filename, wpl stands for "with packet loss"

This client sends PING messages and waits for replies.

Since UDP does not guarantee delivery, we use a timeout
to avoid blocking forever when packets are lost.
"""

import socket
import time


HOST = "127.0.0.1"
PORT = 65433

BUFFER_SIZE = 1024
PING_COUNT = 5

TIMEOUT = 2.0


def create_udp_socket():

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    sock.settimeout(TIMEOUT)

    return sock


def send_ping(sock, i):

    message = "PING"

    print(f"[Client] Send #{i}: {message!r}")

    sock.sendto(message.encode("utf-8"), (HOST, PORT))


def receive_reply(sock, i):

    try:

        data, server_addr = sock.recvfrom(BUFFER_SIZE)

        reply = data.decode("utf-8")

        print(f"[Client] Reply from {server_addr}: {reply!r}")

    except socket.timeout:

        print(f"[Client] Timeout — packet #{i} likely lost or server not responding")


def main():

    sock = create_udp_socket()

    print(f"[Client] UDP Client started → {HOST}:{PORT}\n")

    for i in range(1, PING_COUNT + 1):

        send_ping(sock, i)

        receive_reply(sock, i)

        time.sleep(0.5)

    sock.close()

    print("\n[Client] Finished.")


if __name__ == "__main__":
    main()