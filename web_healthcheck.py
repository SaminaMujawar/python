import sys
from datetime import datetime
from urllib.request import urlopen

urls = ["https://www.google.com", "https://www.github.com"]

def check(url):
    try:
        with urlopen(url, timeout=10) as response:
            return f"UP ({response.status})"
    except (OSError, ValueError) as error:
        return f"DOWN ({error})"

failed = False

with open("health.log", "a") as log:
    for url in urls:
        result = check(url)
        line = f"{datetime.now()} {url} {result}"
        print(line)
        log.write(line + "\n")
        if result.startswith("DOWN"):
            failed = True

if failed:
    sys.exit(1)

