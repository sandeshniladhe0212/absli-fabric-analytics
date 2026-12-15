import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_ingestion_metadata_has_13_tables():
    config = json.loads((ROOT / "config/ingestion_metadata.json").read_text(encoding="utf-8"))
    assert len(config["tables"]) == 13

def test_primary_keys_are_configured():
    config = json.loads((ROOT / "config/ingestion_metadata.json").read_text(encoding="utf-8"))
    assert all(t.get("primary_key") for t in config["tables"])

def test_total_target_is_one_million():
    from importlib.util import spec_from_file_location, module_from_spec
    spec = spec_from_file_location("generator", ROOT / "data_generator/generate_data.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.TOTAL_ROWS == 1_000_000
