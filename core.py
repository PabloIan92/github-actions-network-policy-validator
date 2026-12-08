import json
import ipaddress
import socket
from urllib.parse import urlparse

def validate_ip(ip):
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False

def validate_domain(domain):
    if not isinstance(domain, str) or not domain or len(domain) > 253:
        return False
    labels = domain.split('.')
    if len(labels) < 2:
        return False
    # RFC 3696: top-level domain label must not be all-numeric (prevents invalid IPv4 like 256.256.256.256)
    if labels[-1].isdigit():
        return False
    for label in labels:
        if not label or len(label) > 63:
            return False
        if not (label[0].isascii() and label[0].isalnum()) or not (label[-1].isascii() and label[-1].isalnum()):
            return False
        if any(not (c.isascii() and (c.isalnum() or c == '-')) for c in label):
            return False
    return True

def resolve_domain(domain):
    try:
        return socket.gethostbyname(domain)
    except socket.gaierror:
        return None

def validate_network_policy(policy):
    if not isinstance(policy, list):
        return ["Network policy must be a list of entries"]
    errors = []
    for entry in policy:
        if not isinstance(entry, dict):
            errors.append(f"Policy entry must be an object: {entry}")
            continue
        if 'destination' not in entry:
            errors.append(f"Missing 'destination' in entry: {entry}")
            continue
        destination = entry['destination']
        if not isinstance(destination, str):
            errors.append(f"Invalid destination type in entry: {entry}")
            continue
        parsed_url = urlparse(destination)
        if not parsed_url.scheme:
            errors.append(f"Invalid URL scheme in destination: {destination}")
            continue
        if parsed_url.scheme not in ['http', 'https']:
            errors.append(f"Unsupported URL scheme in destination: {destination}")
            continue
        try:
            host = parsed_url.hostname
        except ValueError:
            host = None
        if not host:
            errors.append(f"Invalid IP address or domain: {parsed_url.netloc}")
            continue
        if validate_ip(host):
            ip = host
        elif validate_domain(host):
            ip = resolve_domain(host)
            if not ip:
                errors.append(f"Could not resolve domain: {host}")
                continue
        else:
            errors.append(f"Invalid IP address or domain: {host}")
            continue
        if 'ports' not in entry:
            errors.append(f"Missing 'ports' in entry: {entry}")
            continue
        ports = entry['ports']
        if not isinstance(ports, list):
            errors.append(f"'ports' should be a list in entry: {entry}")
            continue
        for port in ports:
            if isinstance(port, bool) or not isinstance(port, int) or not (0 < port < 65536):
                errors.append(f"Invalid port number: {port} in entry: {entry}")
    return errors

def process_network_policy(policy_json):
    try:
        policy = json.loads(policy_json)
    except json.JSONDecodeError:
        return {"status": "error", "message": "Invalid JSON format"}
    
    errors = validate_network_policy(policy)
    if errors:
        return {"status": "error", "errors": errors}
    return {"status": "success", "message": "All network policies are valid"}
