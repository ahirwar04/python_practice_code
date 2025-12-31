servers = [
    {"name": "srv1", "status": "running"},
    {"name": "srv2", "status": "stopped"},
    {"name": "srv3", "status": "running"}
]

for server in servers:
    if server["status"] == "running":
        print (server["name"])