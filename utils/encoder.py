import urllib.parse
import base64

def url_encode(payload: str) -> str:
    """URL-encodes the given payload."""
    return urllib.parse.quote(payload)

def double_url_encode(payload: str) -> str:
    """Double URL-encodes the given payload."""
    return urllib.parse.quote(urllib.parse.quote(payload))

def get_base64_decode_command(payload: str, shell: str) -> str:
    """Base64-encodes the given payload and generates a base64 decode command."""
    base64_encoded_payload = base64.b64encode(payload.encode()).decode()
    print(f"BASE_64: {base64_encoded_payload}")

    command = f"echo {base64_encoded_payload} | base64 -d | {shell}"
    print(f"BASE_64 DECODE COMMAND: {command}")

    return command
