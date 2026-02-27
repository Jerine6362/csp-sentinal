import re

def extract_nonce(csp_directives):
    script_src = csp_directives.get("script-src", [])
    for item in script_src:
        if item.startswith("'nonce-"):
            return item.strip("'")[6:]
    return None

def check_nonce_reuse(url, fetch_headers_func):
    nonce_values = []
    for _ in range(2):
        headers = fetch_headers_func(url)
        csp = headers.get("Content-Security-Policy")
        if not csp:
            return {"nonce": None, "reused": False}

        directives = {}
        parts = csp.split(";")
        for part in parts:
            tokens = part.strip().split()
            if tokens:
                directives[tokens[0]] = tokens[1:]

        nonce = extract_nonce(directives)
        if nonce:
            nonce_values.append(nonce)

    if len(set(nonce_values)) == 1:
        return {"nonce": nonce_values[0], "reused": True}

    return {"nonce": nonce_values[0] if nonce_values else None, "reused": False}
