"""Start a long command in the background and read its output by offset
until it ends. A dropped connection loses no output: the next read asks
for the bytes after the last offset.

Needs MEADOW_API_KEY and a stored key for a sandbox provider.
Run: python examples/background_command.py
"""

from meadow import Meadow

with Meadow() as client:
    with client.sandboxes.create(image="python:3.12-slim", timeout_seconds=600, wait=True) as sandbox:
        sandbox.wait_running()
        started = sandbox.exec_background("for i in $(seq 1 5); do echo step $i; sleep 2; done")
        stdout_offset = 0
        while True:
            # Hold each read up to 10 seconds for new output or the end of the command.
            run = client.sandboxes.get_exec(sandbox.id, started.id, stdout_offset=stdout_offset, wait_seconds=10)
            print(run.stdout, end="")
            stdout_offset = run.stdout_offset or stdout_offset
            if run.status != "running":
                print("status", run.status, "exit code", run.exit_code)
                break
