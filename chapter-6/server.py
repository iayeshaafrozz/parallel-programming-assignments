"""Food order server using TCP sockets."""
import socket

MENU = {"burger": 450, "pizza": 1200, "biryani": 350, "fries": 250, "drink": 100}


def make_bill(order):
    """Turn text like 'burger 2, drink 1' into a bill."""
    lines, total = [], 0
    for part in order.lower().split(","):
        words = part.split()
        if len(words) != 2 or words[0] not in MENU or not words[1].isdecimal():
            return f"Invalid order: '{part.strip()}'"
        item, qty = words[0], int(words[1])
        cost = MENU[item] * qty
        total += cost
        lines.append(f"{item} x {qty} = PKR {cost}")
    lines.append(f"Total bill: PKR {total}")
    return "\n".join(lines)


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("127.0.0.1", 9999))
    server.listen()
    print("Server is running. Press Ctrl+C to stop.")
    try:
        while True:
            conn, addr = server.accept()
            with conn:
                order = conn.recv(1024).decode()
                print(f"Order from {addr[0]}:{addr[1]} -> {order}")
                conn.sendall(make_bill(order).encode())
    except KeyboardInterrupt:
        print("\nServer stopped.")
