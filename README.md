#Python Ethical Hacking Toolkit#


Description:

This Python Ethical Hacking Toolkit combines four cybersecurity tools: TCP Port Scanner, WHOIS Lookup, File Hasher, and Log Analyzer. 
The toolkit uses user input to run each tool and display the results, starting with a menu that allows users to select and run each tool.



#Tools Included#

1. TCP Port Scanner - Checks whether a TCP port on an IP address is open or closed
2. WHOIS Lookup - Retrieves domain information
3. File Hasher - Creates a SHA-256 hash of a file
4. Log Analyzer - Counts failed attempts in a log file



#Library Modules / Features#

1. Python3 - Programming Language used to build the toolkit
2. Socket - Checks TCP port connections
3. IP Address - Validate IP Addresses 
4. Subprocess - Runs external WHOIS command
5. Hashlib - Generates SHA-256 file hashes
6. Regular Expressions - Validates domain name
7. File Handling - Opens and reads files
8. OS - Checks if files exist
9. Functions - Organize code 
10. Loops - Repeat menu and inputs
11. Conditions - Handles menu choices and validation
12. User Input - Allows users to communicate with the program
13. Error Handling - Handles invalid user inputs
14. Exception Handling - Uses try and except to prevent errors from crashing the program
15. Modules and Imports - Separates the tools in different python files and connects them to the main program



#Requirements#

1. Python 3
2. Kali Linux or any other Linux environment
3. WHOIS tool
4. No other external tool is required outside the #Library Modules / Features#



#Installing WHOIS#

1. sudo apt update
2. sudo apt install whois


#How to Run#

Open a terminal in the project folder and run:
1. python3 toolkit.py


#Testing#
Each tool was tested through the main menu. Successful tests and error-handling tests are documented in test_cases.md
