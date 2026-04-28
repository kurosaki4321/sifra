import json
import uuid
import socket
import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MEMORY_FILE = BASE_DIR / "Memory" / "memory.json"

class SIFRA:
    def __init__(self):
        self.memories = self.load_memory()
        self.running = True

    # ---------------------------
    # MEMORY SYSTEM (PERSISTENT)
    # ---------------------------
    def load_memory(self):
        if MEMORY_FILE.exists():
            try:
                return json.loads(MEMORY_FILE.read_text())
            except:
                return []
        return []

    def save_memory(self):
        MEMORY_FILE.write_text(json.dumps(self.memories, indent=2))

    def remember(self, content):
        memory = {
            "id": str(uuid.uuid4()),
            "time": datetime.datetime.now().isoformat(),
            "content": content
        }
        self.memories.append(memory)
        self.save_memory()

    # ---------------------------
    # COMMANDS
    # ---------------------------
    def status(self):
        return f"Memories: {len(self.memories)} | Status: Operational"

    def scan_network(self):
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)
        return f"Host: {hostname} | IP: {ip}"

    def process(self, cmd):
        cmd = cmd.lower()

        if cmd in ["exit", "quit"]:
            self.running = False
            return "Shutting down."

        if cmd == "status":
            return self.status()

        if cmd == "scan":
            return self.scan_network()

        if cmd.startswith("learn"):
            data = cmd.replace("learn", "").strip()
            self.remember(data)
            return f"Learned: {data}"

        if cmd == "memory":
            return "\n".join([m["content"] for m in self.memories[-5:]])

        return "Unknown command"

    def run(self):
        print("SIFRA online. Type 'help' if needed.")

        while self.running:
            try:
                cmd = input("> ")
                print(self.process(cmd))
            except KeyboardInterrupt:
                break

if __name__ == "__main__":
    SIFRA().run()
