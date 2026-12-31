import python_nmap

scanner = python_nmap.PortScanner()

results = scanner.scan(
    hosts="192.168.1.194",
    arguments="-F"
)

for host in scanner.all_hosts():
    print(f"Host: {host}")
    print(f"Status: {scanner[host].state()}")

    for protocol in scanner[host].all_protocols():
        ports = scanner[host][protocol].keys()

        for port in ports:
            print(f"Port: {port}")
            print(f"State: {scanner[host][protocol][port]['state']}")
            print(f"Service: {scanner[host][protocol][port]['name']}")