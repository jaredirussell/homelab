#!/usr/bin/env python3

"""Induces a zombie process"""

import os
import time

pid = os.fork()

if pid == 0:
    # Child process instantly exits and becomes a zombie
    os._exit(0)
else:
    # Parent process stays alive without calling wait()
    print(f"PPID: {os.getpid()} | PID: {pid}")
    time.sleep(60)

    # Parent exits and the zombie process is reaped by init/systemd
