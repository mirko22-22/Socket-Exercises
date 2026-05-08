"""
TCP Server — Multi Client (Threaded Version)

This server accepts multiple TCP clients at the same time.
Each client is handled in a separate thread.

Key idea:
    - main thread: only accepts connections
    - worker thread: handles communication with one client
"""

import socket
import threading


HOST = "127.0.0.1"
PORT = 65432
BUFFER_SIZE = 1024


def manage_client(conn, addr):
    """
    This function runs in a separate thread for each client.

    It manages:
        - receiving messages
        - replying with PONG
        - closing the connection
    """

    print(f"[Server] New thread started for {addr}")

    while True:

        data = conn.recv(BUFFER_SIZE)

        # Client disconnected
        if not data:
            print(f"[Server] Client {addr} disconnected")
            break

        message = data.decode("utf-8").strip()

        print(f"[Server] Received from {addr}: {message!r}")

        if message == "PING":
            reply = "PONG"
        else:
            reply = f"Unknown: {message!r}"

        conn.sendall(reply.encode("utf-8"))

        print(f"[Server] Sent to {addr}: {reply!r}")

    conn.close()


def main():

    # Create TCP socket
    server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Allow fast restart
    server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server_sock.bind((HOST, PORT))

    server_sock.listen()

    print(f"[Server] Listening on {HOST}:{PORT}")

    while True:

        # Accept new client
        conn, addr = server_sock.accept()

        print(f"[Server] Accepted connection from {addr}")

        # Create a new thread for this client
        thread = threading.Thread(
            target=manage_client,
            args=(conn, addr)
        )

        # Daemon = thread si chiude quando chiudi il server
        thread.daemon = True

        thread.start()


if __name__ == "__main__":
    main()