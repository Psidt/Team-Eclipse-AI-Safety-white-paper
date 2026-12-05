"""Validate this case's .agl files against the repository schema."""
import json
import pathlib
import sys

from jsonschema import Draft202012Validator, FormatChecker

HERE = pathlib.Path(__file__).resolve().parent
schema = json.loads((HERE.parents[1] / "schemas" / "agl.schema.json").read_text(encoding="utf-8"))
validator = Draft202012Validator(schema, format_checker=FormatChecker())

failed = 0
for path in sorted((HERE / "agl").glob("*.agl")):
    errors = list(validator.iter_errors(json.loads(path.read_text(encoding="utf-8"))))
    failed += bool(errors)
    print(f"{'PASS' if not errors else 'FAIL'}  {path.name}" + (f"  ({errors[0].message[:80]})" if errors else ""))
sys.exit(1 if failed else 0)
