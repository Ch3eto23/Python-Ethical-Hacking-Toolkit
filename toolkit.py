
# Python Ethical Hacking Toolkit

# Import the four tools
import port_scanner
import whois_lookup
import file_hasher
import log_analyzer


# Keep showing the menu until the user exits
while True:

    # Display menu options
    print("\n===== ETHICAL HACKING TOOLKIT =====")
    print("1. TCP Port Scanner")
    print("2. WHOIS Lookup")
    print("3. File Hashing")
    print("4. Log Analyzer")
    print("5. Exit")

    # Ask the user to choose an option
    choice = input("Enter your choice (1-5): ").strip()

    # Run the selected tool
    if choice == "1":
        port_scanner.port_scanner()

    elif choice == "2":
        whois_lookup.whois_lookup()

    elif choice == "3":
        file_hasher.file_hasher()

    elif choice == "4":
        log_analyzer.log_analyzer()

    elif choice == "5":
        print("Exiting toolkit. Goodbye!")
        break

    # Handle invalid choices
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")

