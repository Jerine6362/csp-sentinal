def parse_csp(csp_string):
    directives = {}
    if not csp_string:
        return directives

    parts = csp_string.split(";")
    for part in parts:
        tokens = part.strip().split()
        if tokens:
            directives[tokens[0]] = tokens[1:]
    return directives
