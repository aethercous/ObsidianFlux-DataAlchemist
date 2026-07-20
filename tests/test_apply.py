from src.alchemist import apply_transforms

def test_trim_and_lower():
    rows = [{"city": " New York "}]
    out = apply_transforms(rows, [{"op": "trim", "column": "city"}, {"op": "lower", "column": "city"}])
    assert out[0]["city"] == "new york"
