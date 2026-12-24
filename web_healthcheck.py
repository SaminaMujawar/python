from datetime import datetime
from urllib.request import urlopen
urls=["https: //www.google.com","https: //github.com"]
def check(url):
try:
with urloprn(url, timeout=10) as responce : return f" UP ({responce.status})"
except (OSError, valuerror) as error : return f"DOWN({error})"
with open ("health.log", "a") as log:log.write("server is up\n")
