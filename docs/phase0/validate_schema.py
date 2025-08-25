import json, sys
from jsonschema import Draft202012Validator

SCHEMA_PATH = r"docs/phase0/data_contract.article.schema.json"
SAMPLE_PATH = r"docs/phase0/sample_article.json"

with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
    schema = json.load(f)
with open(SAMPLE_PATH, "r", encoding="utf-8") as f:
    sample = json.load(f)

validator = Draft202012Validator(schema)
errors = sorted(validator.iter_errors(sample), key=lambda e: e.path)

if errors:
    print("Validation FAILED:")
    for e in errors:
        loc = ".".join([str(x) for x in e.path]) or "(root)"
        print(f"- {loc}: {e.message}")
    sys.exit(1)
else:
    print("OK: sample conforms to schema")
