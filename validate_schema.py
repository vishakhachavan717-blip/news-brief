import json
from jsonschema import Draft202012Validator

# BOM-safe schema loader
def load_json_utf8(path):
    with open(path, 'r', encoding='utf-8-sig') as f:
        return json.load(f)

schema = load_json_utf8('docs/phase0/data_contract.article.schema.json')
sample = {
    "id": "sha256:123",
    "title": "Sample Title",
    "url": "https://example.com/x",
    "source": {"name": "Example"},
    "published_at": "2025-08-01T09:00:00Z"
}

Draft202012Validator(schema).validate(sample)
print("OK: sample conforms to schema")
