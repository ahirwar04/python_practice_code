servers = [
    {"name": "srv1", "status": "running"},
    {"name": "srv2", "status": "stopped"},
    {"name": "srv3", "status": "running"}
]


def get_running_servers(servers):
    output = []
    for server in servers:
        if server["status"] == "running":
            output.append(server["name"])
    return output
print(get_running_servers(servers))
