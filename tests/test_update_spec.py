"""scripts/update_spec.py: what the SDK's spec copy keeps, and that it
refuses a copy whose examples do not look made up."""

from __future__ import annotations

from pathlib import Path

import pytest

from tests.conftest import ROOT, load_script

update_spec = load_script("update_spec")

SPEC = {
    "openapi": "3.1.0",
    "info": {"title": "t", "version": "1"},
    "tags": [{"name": "Models"}, {"name": "Sandboxes"}],
    "paths": {
        "/v1/chat/completions": {
            "post": {"tags": ["Models"], "responses": {"200": {"$ref": "#/components/responses/ModelOnly"}}}
        },
        "/v1/sandboxes": {
            "get": {"tags": ["Sandboxes"], "responses": {"200": {"$ref": "#/components/responses/Sandboxes"}}},
        },
    },
    "components": {
        "securitySchemes": {"bearer": {"type": "http", "scheme": "bearer"}},
        "responses": {
            "ModelOnly": {
                "description": "m",
                "content": {"application/json": {"schema": {"$ref": "#/components/schemas/M"}}},
            },
            "Sandboxes": {
                "description": "s",
                "content": {"application/json": {"schema": {"$ref": "#/components/schemas/S"}}},
            },
        },
        "schemas": {"M": {"type": "object"}, "S": {"type": "object", "properties": {"id": {"type": "string"}}}},
    },
}


def test_it_keeps_every_operation_outside_the_models_tag() -> None:
    out = update_spec.filter_spec(SPEC)
    assert list(out["paths"]) == ["/v1/sandboxes"]
    assert sorted(out["components"]["schemas"]) == ["S"]
    assert [t["name"] for t in out["tags"]] == ["Sandboxes"]
    assert "bearer" in out["components"]["securitySchemes"]


def test_a_dangling_reference_fails() -> None:
    broken = {**SPEC, "paths": {"/v1/x": {"get": {"responses": {"200": {"$ref": "#/components/responses/Nope"}}}}}}
    with pytest.raises(SystemExit):
        update_spec.filter_spec(broken)


def test_ids_become_made_up_ones_of_the_same_shape() -> None:
    text = "id: prj_9139df8eef295807df92283d\nparent: prj_9139df8eef295807df92283d\n"
    out = update_spec.fix(text)
    first, second = out.split()[1], out.split()[3]
    assert first == second
    assert first.startswith("prj_0000") and len(first) == len("prj_9139df8eef295807df92283d")


def test_the_copy_names_its_source_commit_and_passes_its_checks(tmp_path: Path) -> None:
    import yaml

    source = tmp_path / "openapi.yaml"
    source.write_text(yaml.safe_dump(SPEC), encoding="utf-8")
    out = tmp_path / "copy.yaml"
    commit = "0" * 39 + "1"
    assert update_spec.main([str(source), "--commit", commit, "--no-generate", "--output", str(out)]) == 0
    text = out.read_text(encoding="utf-8")
    assert f"# Made from the Meadow API spec at commit {commit}." in text
    assert "/v1/chat/completions" not in text


def test_a_value_that_is_not_made_up_fails_and_nothing_is_written(tmp_path: Path) -> None:
    bad = "openapi: 3.1.0\ninfo: {title: t, version: '1', description: 'captured on the hosted beta'}\npaths: {}\n"
    source = tmp_path / "openapi.yaml"
    source.write_text(bad, encoding="utf-8")
    out = tmp_path / "copy.yaml"
    assert update_spec.main([str(source), "--no-generate", "--output", str(out)]) == 1
    assert not out.exists()


def test_the_committed_copy_passes_the_checks() -> None:
    text = (ROOT / "openapi.yaml").read_text(encoding="utf-8")
    assert update_spec.check(text) == []
    header = [line for line in text.splitlines() if line.startswith("#")]
    assert any(line.startswith("# Made from the Meadow API spec at commit ") for line in header)


def test_a_short_commit_is_refused(tmp_path: Path) -> None:
    source = tmp_path / "openapi.yaml"
    source.write_text("openapi: 3.1.0\npaths: {}\n", encoding="utf-8")
    assert (
        update_spec.main([str(source), "--commit", "1b00893e", "--no-generate", "--output", str(tmp_path / "o")]) == 2
    )


def test_it_keeps_the_model_lists_of_the_models_tag() -> None:
    spec = {
        **SPEC,
        "paths": {
            **SPEC["paths"],
            "/v1/models": {
                "get": {
                    "tags": ["Models"],
                    "operationId": "listModels",
                    "responses": {"200": {"$ref": "#/components/responses/ModelOnly"}},
                }
            },
        },
    }
    out = update_spec.filter_spec(spec)
    assert list(out["paths"]) == ["/v1/sandboxes", "/v1/models"]
    assert sorted(out["components"]["schemas"]) == ["M", "S"]
    assert [t["name"] for t in out["tags"]] == ["Models", "Sandboxes"]


def test_a_note_with_a_parenthesis_inside_is_dropped_from_a_summary() -> None:
    text = "A key with one model. The list fields (object, has_more) were added by hand and not captured live."
    assert update_spec.clean_summary(text) == "A key with one model."
