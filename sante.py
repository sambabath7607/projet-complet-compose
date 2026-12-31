import os
import urllib.request

hote = os.environ.get("ALLOWED_HOSTS", "localhost").split(",")[0]
demande = urllib.request.Request(
    "http://localhost:8000/sante/",
    headers={"Host": hote, "X-Forwarded-Proto": "https"},
)
urllib.request.urlopen(demande, timeout=5)