
# Log Analyzer
# Counts failed login attempts in a log file.

import os


def log_analyzer():

    print("\n===== LOG ANALYZER =====")

    # Ask for a log file
    while True:
        file_path = input("Enter log file path: ").strip()

        # Check if the file exists
        if os.path.isfile(file_path):
            break
        else:
            print("File not found. Try again.")

    # Read the log file and count failed logins
    try:
        failed_logins = 0

        with open(file_path, "r", errors="replace") as file:
            for line in file:
                if "failed password" in line.lower():
                    failed_logins += 1

        print("\nFailed login attempts:")
        print(failed_logins)

    except OSError:
        print("Could not read the file.")


# Start the tool
if __name__ == "__main__":
    log_analyzer()
