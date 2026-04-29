import sys
from utils import validate_ip, validate_ports
from scanner import scan_ports

def main():
    try:
        ip = input("Entrez l'adresse IP cible : ").strip()
        if not validate_ip(ip):
            print(" Adresse IP invalide.")
            sys.exit(1)

        ports = input("Entrez la plage de ports (ex: 20-100) : ").strip()
        try:
            start, end = map(int, ports.split("-"))
        except ValueError:
            print(" Format de ports incorrect.")
            sys.exit(1)

        if not validate_ports(start, end):
            print(" Plage de ports invalide.")
            sys.exit(1)

        print(f" Scan en cours sur {ip} de {start} à {end}...")
        open_ports = scan_ports(ip, start, end)

        if open_ports:
            print("\n Ports ouverts trouvés :")
            for port in open_ports:
                print(f" - Port {port}")
        else:
            print("\n Aucun port ouvert détecté.")

    except KeyboardInterrupt:
        print("\n Scan interrompu par l'utilisateur.")
        sys.exit(0)

if __name__ == "__main__":
    main()