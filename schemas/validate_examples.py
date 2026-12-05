"""Validate the example .agl files against agl.schema.json.

Usage: python schemas/validate_examples.py
Requires: pip install jsonschema
Every file in examples/valid must pass; every file in examples/invalid must fail.
"""
import json
import pathlib
import sys

from jsonschema import Draft202012Validator, FormatChecker

HERE = pathlib.Path(__file__).resolve().parent
schema = json.loads((HERE / "agl.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema, format_checker=FormatChecker())

failed = 0
for expected, folder in (("valid", True), ("invalid", False)):
    for path in sorted((HERE / "examples" / expected).glob("*.agl")):
        errors = list(validator.iter_errors(json.loads(path.read_text(encoding="utf-8"))))
        ok = (not errors) == folder
        failed += not ok
        detail = "" if folder or not errors else f"  ({errors[0].message[:80]})"
        print(f"{'PASS' if ok else 'FAIL'}  {expected}/{path.name}{detail}")

print(f"\n{'All examples behaved as expected.' if not failed else f'{failed} example(s) did not behave as expected.'}")
sys.exit(1 if failed else 0)
