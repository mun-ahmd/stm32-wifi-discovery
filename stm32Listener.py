import socket
import netifaces

for interface in netifaces.interfaces():
    addrs = netifaces.ifaddresses(interface)
    print(interface, addrs[netifaces.AF_INET] if netifaces.AF_INET in addrs else None)

HOST = '0.0.0.0'
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))
sockAddr = sock.getsockname()
print(f'address: {sockAddr}')

try:
    while 1:
        data, addr = sock.recvfrom(128)
        print(f"Received {data.decode()} from {addr}")
except Exception as e:
    print(f"Exception encountered: {e}")
finally:
    sock.close()
