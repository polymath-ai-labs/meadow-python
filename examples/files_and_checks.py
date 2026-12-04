"""Write and list files in a sandbox, run a command that must succeed, and
point the OpenAI SDK at Meadow.

Needs MEADOW_API_KEY and a stored key for a sandbox provider. `files.list`
needs the `sandbox-file-ops` feature; while it is off for your account it
raises FeatureDisabledError. Run: python examples/files_and_checks.py
"""

import meadow

with meadow.Meadow() as client:
    print("OpenAI SDK base URL:", client.models.openai_base_url())

    with client.sandboxes.create(image="python:3.12-slim", wait=True) as sandbox:
        sandbox.files.write("/tmp/project/main.py", "print('hello from main.py')\n")
        sandbox.exec("python /tmp/project/main.py", check=True, on_stdout=lambda text: print(text, end=""))

        try:
            for entry in sandbox.files.list("/tmp/project"):
                print(entry.path, entry.size)
        except meadow.FeatureDisabledError as err:
            print("file listing is off for this account:", err.feature)

        try:
            sandbox.exec("test -f /tmp/project/missing.txt", check=True)
        except meadow.CommandFailedError as err:
            print("the check failed with exit code", err.exit_code)
