#!/usr/bin/env python3
import os, shlex, sys, signal

signal.signal(signal.SIGINT, lambda s,f: print())

def find(cmd):
    if os.path.isabs(cmd) or cmd.startswith("."):
        return cmd if os.path.isfile(cmd) and os.access(cmd, os.X_OK) else None
    for d in os.environ.get("PATH","").split(":"):
        f = os.path.join(d, cmd)
        if os.path.isfile(f) and os.access(f, os.X_OK):
            return f
    return None

def builtin(cmd, args):
    if cmd == "cd":
        try: os.chdir(args[0] if args else os.path.expanduser("~"))
        except: pass
        return True
    if cmd == "pwd":
        print(os.getcwd())
        return True
    if cmd == "clear":
        print("\033c", end="")
        return True
    if cmd == "ls":
        path = args[0] if args else "."
        try: print("  ".join(os.listdir(path)))
        except: print(f"ls: cannot access '{path}'")
        return True
    if cmd == "pussy":
        print("evil 64 FORCED me to do this")
        return True
    return False

while True:
    try: line = input(f"elo:{os.getcwd()}$ ").strip()
    except EOFError: break
    if not line: continue
    if line == "exit": break

    try: parts = shlex.split(line)
    except: print("syntax error"); continue

    cmd, *args = parts

    if builtin(cmd, args):
        continue

    f = find(cmd)
    if not f:
        print(f"{cmd}: command not found")
        continue

    pid = os.fork()
    if pid == 0:
        try: os.execv(f, [f, *args])
        except: os._exit(1)
    else:
        os.waitpid(pid,0)
