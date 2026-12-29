import json, os, sys

FILE = "tasks.json"

def load():
    return json.load(open(FILE)) if os.path.exists(FILE) else []

def save(tasks):
    json.dump(tasks, open(FILE, "w"))

COMMANDS = {}
def view():
    for i, t in enumerate(load(), 1):
        print(i, t)

COMMANDS["view"] = view

if __name__ == "__main__":
    name, *args = sys.argv[1:] or ["help"]
    if name in COMMANDS:
        COMMANDS[name](*args)
    else:
        print("commands:", ", ".join(COMMANDS))
