
# TCP Port Scanner
# Checks whether a TCP port is open or closed.

import socket
import ipaddress



def port_scanner():

    print("\n===== TCP PORT SCANNER =====")

    # Get and validate the target IP
    while True:
        target = input("Enter IP address: ").strip()

        try:
            ipaddress.ip_address(target)
            break
        except ValueError:
            print("Invalid IP address. Please try again.")

    # Get and validate the port
    while True:
        port = input("Enter port (1-65535): ").strip()

        if port.isdigit() and 1 <= int(port) <= 65535:
            port = int(port)
            break
        else:
            print("Invalid port. Enter a number between 1 and 65535.")

    # Check the connection
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(3)
            result = s.connect_ex((target, port))

        if result == 0:
            print(f"Port {port} is OPEN.")
        else:
            print(f"Port {port} is CLOSED or unavailable.")

    except OSError:
        print("Connection error. Unable to complete the scan.")


# Run the scanner when called directly
if __name__ == "__main__":
    port_scanner()

