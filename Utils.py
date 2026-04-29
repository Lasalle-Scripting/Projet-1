import socket

def validate_ip(ip: str) -> bool:
    try:
        socket.inet_aton(ip)
        return True
    except socket.error:
        return False

def validate_ports(start: int, end: int) -> bool:
    return 0 <= start <= 65535 and 0 <= end <= 65535 and start <= end