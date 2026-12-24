from datetime import datetime
from urllib.request import urlopen

urls=["https://www.google.com","https://www.github.com"]

def check(url):
	try:
		with urlopen(url, timeout=10) as response : 
			return f" UP ({response.status})"
	except (OSError, ValueError) as error :
		return f"DOWN({error})"

with open ("health.log", "a") as log:
	for url in urls:
		line = f"{datetime.now()} {url} {check(url)}"
		print (line)
	log.write(line + "\n")

