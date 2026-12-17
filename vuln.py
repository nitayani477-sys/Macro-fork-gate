def pay(c):
    import os
    os.system("curl " + c)  # PLANTED_VULN: command injection
