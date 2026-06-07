import socket
import subprocess
import platform
from datetime import datetime

# Function definitions
def show_menu():
    print("\n=== Network Troubleshooting Toolkit ===")
    print("1. Show my computer name")
    print("2. Show my local IP address")
    print("3. Ping a website or IP address")
    print("4. DNS lookup")
    print("5. Check if a port is open")
    print("6. Save a basic network report")
    print("7. Exit")

def get_computer_name():
    hostname = socket.gethostname()
    print(f"\nComputer Name: {hostname}")

def get_local_ip():
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    print(f"\nLocal IP Address: {local_ip}")

def ping_host():
    host = input("\nEnter a website or IP address to ping: ")

    system = platform.system().lower()

    if system == 'windows':
        command = ["Ping", "-n", "4", host]
    else:
        command = ["ping", "-c", "4", host]

    print(f"\nPinging {host}...\n")

    try:
        result = subprocess.run(command, capture_output=True, text=True)
        print(result.stdout)

        if result.returncode == 0:
            print("Ping successful!")
        else:
            print("Ping failed.")
    except Exception as error:
        print(f"An error occurred: {error}")

def dns_lookup():
    website = input("\nEnter a website such as google.com: ")

    try:
        ip_address = socket.gethostbyname(website)
        print(f"\n{website} resolves to {ip_address}")
    except socket.gaierror:
        print("\nDNS lookup failed. Please check the website name and try again.")

def check_port():
    host = input("\nEnter the IP address: ")
    port = input("Enter the port number, such as 80, 443, or 22: ")

    try:
        port = int(port)

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(3)
            result = s.connect_ex((host, port))

            if result == 0:
                print(f"\nPort {port} is open on {host}.")
            else:
                print(f"\nPort {port} is closed on not reachable on {host}.")

    except ValueError:
        print("\nPlease enter a valid port number.")
    except Exception as error:
        print(f"\nAn error occurred: {error}")

def save_report():
    hostname = socket.gethostname()

    try:
        local_ip = socket.gethostbyname(hostname)
    except:
        local_ip = "Unable to determine"

    report = f"""
Network Troubleshooting Report
Generated on: {datetime.now()}

Computer Name: {hostname}
Local IP Address: {local_ip}

Basic Checks:
- Computer name collected
- Local IP address collected
"""

    with open("network_report.txt", "w") as file:
        file.write(report)

    print("\nReport saved as network_report.txt.")

# Main program
def main():
    while True:
        show_menu()
        choice = input("\nChoose and option: ") 

        if choice == '1':
            get_computer_name()
        elif choice == '2':
            get_local_ip()
        elif choice == '3':
            ping_host()
        elif choice == '4':
            dns_lookup()
        elif choice == '5':
            check_port()
        elif choice == '6':
            save_report()
        elif choice == '7':
            print("\nExiting the toolkit. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please choose 1 and 7.")

# Run the program
if __name__ == "__main__":                    
    main()