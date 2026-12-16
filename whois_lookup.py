
# WHOIS Lookup
# Finds information about a domain.

import subprocess
import re


def whois_lookup():

    print("\n===== WHOIS LOOKUP =====")

    # Ask for a domain
    while True:
        domain = input("Enter domain name: ").strip().lower()

        # Check if the domain is valid
        if re.fullmatch(r"[a-z0-9-]+(\.[a-z0-9-]+)+", domain):
            break
        else:
            print("Invalid domain. Try again.")

    # Run the WHOIS command
    try:
        result = subprocess.run(
            ["whois", domain],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.stdout.strip():
            print("\nWHOIS Results:")
            print(result.stdout)
        else:
            print("No WHOIS information found.")

    except FileNotFoundError:
        print("WHOIS is not installed.")

    except subprocess.TimeoutExpired:
        print("WHOIS lookup timed out.")

    except OSError:
        print("Could not run WHOIS lookup.")


# Start the tool
if __name__ == "__main__":
    whois_lookup()
