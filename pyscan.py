import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

SUBNET = "192.168.237.0/24"
PORTS = range(1, 65535)
CONNECT_TIMEOUT = 0.5
# Cap in-flight connects so the full port sweep finishes without a per-port sleep.
MAX_WORKERS = 256


def hosts_for_subnet(cidr):
    network = ipaddress.ip_network(cidr, strict=True)
    return [str(host) for host in network.hosts()]


def probe_port(host, port, timeout):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        sock.connect((host, port))
    except OSError:
        return False
    else:
        return True
    finally:
        sock.close()


def scan_host(host, ports, timeout=CONNECT_TIMEOUT, max_workers=MAX_WORKERS):
    open_ports = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(probe_port, host, port, timeout): port for port in ports
        }
        for future in as_completed(futures):
            port = futures[future]
            if future.result():
                open_ports.append(port)
                print(f"{host}:{port} is open")
    return open_ports


def main():
    for host in hosts_for_subnet(SUBNET):
        scan_host(host, PORTS)


if __name__ == "__main__":
    main()
