"""List every running machine across pages, and handle a typed error.

Needs MEADOW_API_KEY. Run: python examples/list_and_errors.py
"""

import meadow

with meadow.Meadow() as client:
    # Iterating over a page fetches the pages after it as needed.
    for machine in client.machines.list(status="running", limit=20):
        print(machine.id, machine.name, machine.provider, machine.created_at)

    try:
        client.machines.get("mch_0000000000000000000000ff")
    except meadow.NotFoundError as err:
        print("not found:", err.code, "request id", err.request_id)
