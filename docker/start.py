import socket
import os
import subprocess

def find_free_port(start=6333):
    port = start

    while True:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("localhost", port)) != 0:
                return port
            port += 1

qdrant_port = find_free_port()

print(f" Using Qdrant port: {qdrant_port}")

os.environ["QDRANT_PORT"] = str(qdrant_port)

subprocess.run(["docker-compose", "up", "--build"])