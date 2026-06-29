from concurrent.futures import ThreadPoolExecutor, as_completed
import socket


def scan_port(ip, port):

    try:
        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(1)

        result = sock.connect_ex((ip, port))

        sock.close()

        if result == 0:
            return port

    except:
        pass

    return None


def scan_ports(ip, ports):

    open_ports = []

    total = len(ports)
    completed = 0

    with ThreadPoolExecutor(max_workers=100) as executor:

        futures = {
            executor.submit(scan_port, ip, port): port
            for port in ports
        }

        for future in as_completed(futures):

            completed += 1

            percent = (completed / total) * 100

            bar_length = 30
            filled = int(bar_length * completed / total)

            bar = "#" * filled + "-" * (bar_length - filled)

            print(
                f"\r[{bar}] {percent:.1f}%",
                end="",
                flush=True
            )

            result = future.result()

            if result:
                open_ports.append(result)

    print()

    return sorted(open_ports)
