# Contributing

## Set up

You need [uv](https://docs.astral.sh/uv/). `scripts/generate` and `scripts/test` use a pinned uv Docker image when uv is not installed.

```bash
git clone https://github.com/polymath-ai-labs/meadow-python.git
cd meadow-python
make test
```

`make test` runs ruff, mypy (the package, and the examples and scripts in strict mode), the check that `_sync_api.py` is current, and the unit tests. It never calls a live Meadow. `PYTHON=3.11 make test` runs it on another supported version.

## What is generated

| Path | Made by | Edit by hand? |
| --- | --- | --- |
| `openapi.yaml` | `scripts/update_spec.py`, from Meadow's full spec | No |
| `src/meadow/_generated/` | `scripts/generate`: openapi-python-client 0.30.0, then `scripts/redact_reprs.py`, `scripts/stub_client.py`, `scripts/add_request_id.py`, `scripts/open_enums.py` and ruff | No |
| `src/meadow/_sync_api.py` | `scripts/make_sync.py`, from `_async_api.py` | No |
| everything else | people | Yes |

`scripts/open_enums.py` makes every generated enum a subclass of `OpenStrEnum`, which takes a value the spec does not list, so an answer with a new enum value still parses. Do not undo it by hand: change the script.

The generator version, its config (`scripts/openapi-python-client.yaml`) and the ruff version are pinned in the repository, so `make generate` gives the same files on every machine. On a clean checkout it changes nothing. CI runs `make check-generated`, which regenerates and fails on any difference.

To change the sync client, edit `src/meadow/_async_api.py` and run `python3 scripts/make_sync.py`.

## Take a new version of Meadow's spec

The SDK is generated from a copy of Meadow's OpenAPI spec. Nothing pulls a new spec in automatically.

The "Sync with API" workflow (`.github/workflows/sync-with-api.yml`, started by hand from the Actions tab) does steps 1 and 2 and runs the tests, then opens a pull request that records the spec's source and commit and names the operations with no method. With no input it takes `https://api.usemeadow.ai/openapi.yaml`, which needs no token: the hosted API serves `api/openapi.yaml` of the build it runs, byte for byte, and names that build's commit in the `X-Meadow-Commit` header. To take the spec at another commit, give it a Meadow commit SHA: it reads `api/openapi.yaml` at that commit with the `MEADOW_SPEC_TOKEN` secret, a fine-grained token with Contents: read on `polymath-ai-labs/meadow` only. Without the secret, or when that read fails, it says so and takes the hosted spec (`scripts/fetch-api-spec`). Opening the pull request needs the repository setting "Allow GitHub Actions to create and approve pull requests"; with it off, the run pushes the branch and prints the link to open the pull request by hand. CI does not start on a pull request the workflow opens: close and reopen it, or push a commit. The hand-written steps that follow are still yours. The workflow never publishes, tags or releases.

1. Get the new `openapi.yaml` from the Meadow API repository and note its commit.
2. Run:

   ```bash
   make update-spec SPEC=/path/to/openapi.yaml COMMIT=<40-digit commit>
   ```

   This writes `openapi.yaml` (the operations outside the Models tag, with made-up example values, and the commit in its header), then runs `make generate`. It writes nothing and exits 1 if an example value in the result does not look made up.
3. Run `make test`. Fix the hand-written layer (`src/meadow/_async_api.py`, `src/meadow/_operations.py`) where an operation was added, removed or changed, then run `python3 scripts/make_sync.py`. A new operation fails `tests/test_coverage.py` until it has a method and a line in that test's `WRAPPED` table, or a line with the reason in `NOT_WRAPPED`; add a wrapped one to the README's method table too.
4. Add a `CHANGELOG.md` entry under `[Unreleased]` for every change a caller can see.
5. Open a pull request with the spec copy, the generated code and the hand-written changes together.

When an operation leaves the spec, its generated module goes away and `make test` fails where the hand-written layer still calls it. Remove that method from `_async_api.py`, `_operations.py` and the README's method table, and list it under "Removed" in the changelog.

## Tests

- Every test talks to an in-process fake server through httpx's `MockTransport`. No unit test reaches the network.
- A change to what is sent needs a test that reads the request the fake server received, for the sync and the async client.
- The contract test runs the README quickstart, and one or more calls for each group of the client, against a live Meadow. It makes one machine at a time, of the smallest size, and a project and a key, and deletes them. It also uploads a tiny build context, which has no delete call and expires 24 hours after its last use. It can cost money, and it needs an explicit opt-in:

  ```bash
  MEADOW_API_KEY=mdw_... MEADOW_CONTRACT_TEST=1 scripts/contract
  ```

## Commits and pull requests

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/). A pull request needs green CI and one approval.

## Releases

Before the first release, once:

- On PyPI, add a trusted publisher for the distribution name in `pyproject.toml` (a "pending publisher" until the project exists): owner `polymath-ai-labs`, repository `meadow-python`, workflow `release.yml`, environment `pypi`.
- On GitHub, create the environment `pypi` with required reviewers, so a person approves each upload.

Each release:

1. Set the version in `pyproject.toml` and in `src/meadow/_version.py`. A unit test fails when they differ.
2. Rename `[Unreleased]` in `CHANGELOG.md` to `[<version>] - <date>`. A unit test fails when the version has no dated heading.
3. Merge to `main`, then push the tag `v<version>` on that commit. `.github/workflows/release.yml` checks that the tag is on `main` and matches both version values, runs the tests, builds the sdist and wheel, checks that the installed wheel reports the version, and publishes to PyPI by trusted publishing in the `pypi` environment. No PyPI token is stored.

## The distribution name

The package is published as `meadow-python` and imported as `meadow`. The distribution name is the `name` in `pyproject.toml`. To publish under another name:

1. Change `name` in `pyproject.toml`, then run `uv lock`.
2. Run `make test`. `tests/test_distribution.py` fails until the install line in `README.md` and the name in `SECURITY.md` say the new name.
3. Add the trusted publisher for the new name on PyPI, as above.

The import name, `release.yml` and the generator config do not change. The `User-Agent` the client sends starts with `meadow-python/`; it names the SDK, and changes only if you also change `user_agent()` in `src/meadow/_async_api.py` and its test.
