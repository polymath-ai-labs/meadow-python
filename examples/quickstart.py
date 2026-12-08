"""The Quickstart from the README. Needs MEADOW_API_KEY and a stored key for a
machine provider. Run: python examples/quickstart.py"""

from meadow import Meadow

with Meadow() as client:
    with client.machines.create(
        image="python:3.12-slim",
        name="my-first-machine",
        resources={"cpu": 1, "memory_mb": 1024},
        timeout_seconds=600,
        wait=True,
    ) as machine:
        machine.wait_running()
        print("machine", machine.id, "is running on", machine.provider)

        result = machine.exec("python --version && echo hello from the machine")
        print("exit code", result.exit_code)
        print(result.stdout, end="")

        machine.upload_file("/tmp/hello.txt", "hello from your machine\n")
        print(machine.download_file("/tmp/hello.txt").decode(), end="")

        for event in machine.exec_stream("for i in 1 2 3; do echo line $i; sleep 1; done"):
            if event.event == "stdout":
                print(event.data, end="")
            elif event.event == "exit":
                print("stream exit code", event.exit_code)
