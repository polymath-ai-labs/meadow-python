"""Run code in a sandbox's kept interpreter, then read the sandbox's log
and one sample of its CPU, memory and disk use.

Needs MEADOW_API_KEY, a stored key for E2B or Daytona, and the
sandbox-code-interpreter, sandbox-logs and sandbox-metrics features. Each is
off by default and may be off for your account: then the call raises
meadow.FeatureDisabledError with the flag in err.feature.
Run: python examples/code_logs_and_metrics.py
"""

from meadow import FeatureDisabledError, Meadow

with Meadow() as client:
    with client.sandboxes.create(capabilities=["code_interpreter"], wait=True) as sandbox:
        try:
            first = sandbox.code.run("2 + 2", new_context=True)
            print("2 + 2 =", first.results[0].text if first.results else None)
            for line in sandbox.logs.list(limit=20):
                print(line.timestamp, line.message)
            metrics = sandbox.metrics.get()
            print("cpu", metrics.cpu.used_percent, "memory", metrics.memory.used_bytes)
        except FeatureDisabledError as err:
            print("this feature is off for your account:", err.feature)
