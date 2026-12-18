import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
recipes = json.loads((root / "catalog.json").read_text(encoding="utf8"))
schemas = json.loads(Path(sys.argv[1]).read_text(encoding="utf8"))["tools"]
tools = {s["name"]: s["inputSchema"] for s in schemas}
seen = set()

def validate(value, schema):
    types = {"string": str, "number": (int, float), "object": dict, "array": list, "boolean": bool}
    assert isinstance(value, types[schema["type"]]), value
    if "enum" in schema:
        assert value in schema["enum"], value
    if schema["type"] == "number":
        assert type(value) != bool and schema.get("minimum", value) <= value <= schema.get("maximum", value)
    if isinstance(value, list):
        for item in value:
            validate(item, schema["items"])
    if isinstance(value, dict):
        assert set(schema.get("required", [])) <= value.keys()
        fields = schema.get("properties", {})
        for key, item in value.items():
            if key in fields:
                validate(item, fields[key])

assert len({r["path"] for r in recipes}) == len(recipes)
for recipe in recipes:
    page = (root / recipe["path"]).read_text(encoding="utf8")
    blocks = re.findall(r"```json\n(.*?)\n```", page, re.S)
    assert list(map(json.loads, blocks)) == [s["arguments"] for s in recipe["steps"]], recipe["path"]
    for step in recipe["steps"]:
        seen.add(step["name"])
        validate(step["arguments"], tools[step["name"]])
assert seen == set(tools), seen.symmetric_difference(tools)
print(len(recipes), "recipes checked against", len(tools), "tools")
