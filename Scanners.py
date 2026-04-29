import socket
import time

def scan_ports(ip: str, start_port: int, end_port: int, delay: float = 0.5):
    open_ports = []
    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result = s.connect_ex((ip, port))
        if result == 0:
            open_ports.append(port)
        s.close()
        time.sleep(delay)  # simulation du délai
    return open_ports