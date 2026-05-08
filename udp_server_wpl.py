"""
UDP Server — Exercise 3 (Unreliable Channel Simulation)
In the filename, wpl stands for "with packet loss"

This server simulates packet loss in a UDP network.

Concept:
    UDP does not guarantee delivery.
    To simulate this behavior, we randomly drop responses
    using a probability factor.
"""

import socket
import random


HOST = "127.0.0.1"
PORT = 65433

BUFFER_SIZE = 1024

# Probability of dropping a packet (0.3 = 30%)
DROP_PROBABILITY = 0.3


def create_udp_socket():

    return socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


def bind_server(sock):

    sock.bind((HOST, PORT))

    print(f"[Server] Listening on {HOST}:{PORT}")
    print("[Server] Packet loss simulation enabled\n")


def process_message(message):

    if message == "PING":
        return "PONG"

    return f"Unknown: {message!r}"


def main():

    sock = create_udp_socket()
    bind_server(sock)

    while True:

        data, client_addr = sock.recvfrom(BUFFER_SIZE)

        message = data.decode("utf-8").strip()

        print(f"[Server] Received {message!r} from {client_addr}")

        reply = process_message(message)

        # ── Packet loss simulation ─────────────────────────────
        if random.random() < DROP_PROBABILITY:

            print("[Server] Dropped reply (simulated packet loss)\n")

            continue

        # ── Send reply normally ────────────────────────────────
        sock.sendto(reply.encode("utf-8"), client_addr)

        print(f"[Server] Sent {reply!r} to {client_addr}\n")


if __name__ == "__main__":
    main()