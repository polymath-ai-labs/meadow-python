# Every target needs uv (https://docs.astral.sh/uv/). scripts/generate and
# scripts/test fall back to a pinned uv Docker image when uv is missing.
.PHONY: help test generate check-generated update-spec build

help:
	@echo "make test                         lint, type check and unit tests"
	@echo "make generate                     regenerate the generated code from openapi.yaml"
	@echo "make check-generated              regenerate and fail on any difference"
	@echo "make update-spec SPEC=path/to/openapi.yaml [COMMIT=sha]"
	@echo "                                  take a new Meadow API spec and regenerate"
	@echo "make build                        build the sdist and wheel into dist/"

test:
	scripts/test

generate:
	scripts/generate
	python3 scripts/make_sync.py

check-generated: generate
	git diff --exit-code
	test -z "$$(git status --porcelain)"

update-spec:
	@test -n "$(SPEC)" || { echo "usage: make update-spec SPEC=path/to/openapi.yaml [COMMIT=sha]" >&2; exit 2; }
	uv run --frozen python scripts/update_spec.py "$(SPEC)" $(if $(COMMIT),--commit "$(COMMIT)")

build:
	uv build
