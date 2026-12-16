Test Cases - Python Ethical Hacking Toolkit

1. TCP Port Scanner:
    * Successfull Test: Entered a valid IP address (192.168.1.1) and the port (80) and the scanner checkd the connection and reported if it was closed or open.
    * ErrorTest: Entered an invalid IP address (192.268.1.1) and the program rejected it and asked for a valid IP address.
	* The Scanner was also tested with an invalid port input (hello) and the program rejected the input and asked for a valid port number. 

2. WHOIS Lookup:
    * Successfull Test: Enterd google.com and the program successfully ran the WHOIS command and displayed the domain information.
    * Error Test: Entered an invalid domain name and the program rejected the input and prompted for another domain.

3. File Hasher:
    * Successfull Test: enteted the file path /etc/hostname and the program read the file and successfully generated a SHA-256 hash.
    * Error Test: Entered an incorrect file path and the program rejected it and prompted for another one.

4. Log Analyzer:
    * Successful Test: Used a sample file called test_log.txt containing 3 failed login attempts and 1 valid login attempt. The program correctly counted all three attempts.
    * Error Test: Entered an incorrect log file path and the program rejected it and prompted for another one.

5. Main Menu:
    * Error Testing: Entered an invalid menu choice (hello, 67, ??). The program rejected it and prompted the menu again.
