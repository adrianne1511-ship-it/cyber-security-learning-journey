import python_nmap

scanner = python_nmap.PortScanner()

results = scanner.scan(
    hosts="192.168.1.194",
    arguments="-F"
)

print(results)