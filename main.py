import json
import time
import os
from mcstatus import JavaServer
with open("config.json", "r") as f:
    config = json.load(f)

server_ip = config["ServerAddress"]
server_port = config["ServerPort"]
email = os.environ.get("MC_EMAIL")
password = os.environ.get("MC_PASSWORD")

def check_server_status():
    """Check if the server is online"""
    try:
        server = JavaServer.lookup(f"{server_ip}:{server_port}")
        status = server.status()
        
        description = str(status.description)
        if "OFFLINE" in description.upper():
            print("Server Status: OFFLINE (not started on FalixNodes)")
            return False
        
        print(f"Server: {status.description}")
        print(f"Players: {status.players.online}/{status.players.max}")
        print(f"Version: {status.version.name}")
        print(f"Latency: {status.latency:.2f}ms")
        return True
    except Exception as e:
        print(f"Server unreachable: {e}")
        return False

def start_bot():
    print("=" * 50)
    print("Gold SMP Server Monitor")
    print(f"Checking: {server_ip}:{server_port}")
    print("=" * 50)
    
    if check_server_status():
        print("\nServer is ONLINE!")
    else:
        print("\nServer is OFFLINE!")

if __name__ == "__main__":
    while True:
        try:
            start_bot()
            print("\nNext check in 30 seconds...\n")
            time.sleep(30)
        except Exception as e:
            print("Error:", e)
            time.sleep(5)
