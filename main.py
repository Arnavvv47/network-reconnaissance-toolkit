from utils.resolver import resolve_target
from utils.services import COMMON_SERVICES

from scanner.port_scanner import scan_ports
from scanner.banner_grabber import grab_banner
from scanner.http_fingerprint import fingerprint_http

from reports.report_generator import save_report
from utils.formatter import print_report


COMMON_PORTS = range(1, 1001)


def main():

    target = input("Target: ")

    ip = resolve_target(target)

    if not ip:
        print("[-] Unable to resolve target.")
        return

    print(f"\n[+] Target: {target}")
    print(f"[+] IP: {ip}")

    print("\n[+] Scanning ports...\n")

    open_ports = scan_ports(ip, COMMON_PORTS)

    if not open_ports:
        print("[-] No open ports found.")
        return

    report = {
        "target": target,
        "ip": ip,
        "results": []
    }

    for port in open_ports:

        service = COMMON_SERVICES.get(
            port,
            "Unknown"
        )

        # Use HTTP fingerprinting for web servers
        if port == 80:

            banner = fingerprint_http(
                ip,
                port
            )

        else:

            banner = grab_banner(
                ip,
                port
            )

        report["results"].append({
            "port": port,
            "service": service,
            "banner": banner
        })

    print_report(
        target,
        ip,
        report["results"]
    )

    save_report(report)

    print("\n[+] Report saved successfully!")


if __name__ == "__main__":
    main()
