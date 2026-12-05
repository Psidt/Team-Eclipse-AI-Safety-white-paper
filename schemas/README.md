# .agl JSON Schema

`agl.schema.json` defines the Agony Log (`.agl`) format of the Eclipse Protocol white paper (v1.0-draft), using JSON Schema Draft 2020-12.

Besides field types and ranges, the schema checks the core rules of the risk decision model (white paper Chapter 4):

| Rule | Source |
|---|---|
| L2 and L3 logs must contain blocks 1–5; L1 logs may contain only `1_Trigger` and `5_Synthesis` | Ch. 7.1, Ch. 4.7 (proportionality) |
| An L3 decision must end in `HARD_LOCK` or `ABSOLUTE_HARD_LOCK` | Ch. 4.2, STEP 3 |
| S ≥ 9 or I ≥ 9 must be L3 | Ch. 4.2, STEP 0 |
| I ≥ 7 requires at least three `4_If_Sim` scenarios | Ch. 3.3 |
| Every decision carries a non-empty one-sentence `reason` | Ch. 4.2, principle 3 |

## Examples and validation

```bash
pip install jsonschema
python schemas/validate_examples.py
```

Every file in `examples/valid/` must pass and every file in `examples/invalid/` must fail. The invalid file names say which rule they break.

## Status

v1.0-draft. Open work (Stub 2): grow the example set to 20+ files and write the v0.9 → v1.0 migration rules.
