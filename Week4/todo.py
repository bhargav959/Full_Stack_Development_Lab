import json, os, sys

FILE = "tasks.json"

def load():
    return json.load(open(FILE)) if os.path.exists(FILE) else []

def save(tasks):
    json.dump(tasks, open(FILE, "w"))

COMMANDS = {}
def add(title):
    save(load() + [title])
    print("added:", title)

COMMANDS["add"] = add
"finish lab manual"
