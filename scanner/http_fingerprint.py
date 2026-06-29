import socket


def fingerprint_http(ip, port=80):

    try:

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(3)

        sock.connect((ip, port))

        request = (
            "GET / HTTP/1.1\r\n"
            f"Host: {ip}\r\n"
            "Connection: close\r\n\r\n"
        )

        sock.send(request.encode())

        response = sock.recv(4096).decode(
            errors="ignore"
        )

        sock.close()

        for line in response.split("\r\n"):

            if line.lower().startswith("server:"):
                return line.replace(
                    "Server:",
                    ""
                ).strip()

        return "HTTP Server Detected"

    except:
        return "Unknown"
