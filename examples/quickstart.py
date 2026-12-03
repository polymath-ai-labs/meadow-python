"""The Quickstart from the README. Needs MEADOW_API_KEY and a stored key for a
sandbox provider. Run: python examples/quickstart.py"""

from meadow import Meadow

with Meadow() as client:
    with client.sandboxes.create(
        image="python:3.12-slim",
        name="my-first-sandbox",
        resources={"cpu": 1, "memory_mb": 1024},
        timeout_seconds=600,
        wait=True,
    ) as sandbox:
        sandbox.wait_running()
        print("sandbox", sandbox.id, "is running on", sandbox.provider)

        result = sandbox.exec("python --version && echo hello from the sandbox")
        print("exit code", result.exit_code)
        print(result.stdout, end="")

        sandbox.upload_file("/tmp/hello.txt", "hello from your machine\n")
        print(sandbox.download_file("/tmp/hello.txt").decode(), end="")

        for event in sandbox.exec_stream("for i in 1 2 3; do echo line $i; sleep 1; done"):
            if event.event == "stdout":
                print(event.data, end="")
            elif event.event == "exit":
                print("stream exit code", event.exit_code)
