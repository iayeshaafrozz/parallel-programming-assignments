"""Food order client using TCP sockets."""
import socket

print("Menu: burger 450, pizza 1200, biryani 350, fries 250, drink 100")
order = input("Enter order (e.g. burger 2, drink 1): ")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect(("127.0.0.1", 9999))
    client.sendall(order.encode())
    client.shutdown(socket.SHUT_WR)
    reply = b""
    while chunk := client.recv(1024):
        reply += chunk

print(reply.decode())
