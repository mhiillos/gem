import gem.cli
from gem.cli import main

def fake_update(monkeypatch, fetch_1h_result, fetch_mapping_result):
  backfill_calls = []
  monkeypatch.setenv("DB_URL", "postgresql://unused")
  monkeypatch.setattr(gem.cli, "fetch_1h", lambda: fetch_1h_result)
  monkeypatch.setattr(gem.cli, "fetch_mapping", lambda: fetch_mapping_result)
  monkeypatch.setattr(gem.cli, "backfill", lambda: backfill_calls.append(True))
  return backfill_calls

def test_update_succeeds_when_both_fetches_succeed(monkeypatch):
  backfill_calls = fake_update(monkeypatch, "prices.json", "items.json")

  assert main(["update"]) == 0
  assert backfill_calls == [True]

def test_update_fails_but_still_backfills_when_a_fetch_fails(monkeypatch):
  backfill_calls = fake_update(monkeypatch, None, "items.json")

  assert main(["update"]) == 1
  assert backfill_calls == [True]

def test_unknown_command_fails(monkeypatch):
  monkeypatch.setenv("DB_URL", "postgresql://unused")

  assert main(["fooo"]) == 1

def test_missing_argument_fails(monkeypatch):
  monkeypatch.setenv("DB_URL", "postgresql://unused")

  assert main(["analyze"]) == 1
  assert main(["graph"]) == 1
