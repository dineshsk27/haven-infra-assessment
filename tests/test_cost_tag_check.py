"""
Write tests here proving:
  1. Happy path: running the check against fixtures/plan.json flags the resources that are
     missing `landlord_account_id` and passes the rest. Work out the right result for every
     entry in the fixture from the rules in scripts/cost_tag_check.py.
  2. Idempotency: running the check twice against the same plan file produces the same
     result both times, with no duplicated output.

Use a test double / your own in-memory plan dict where you don't need a real file on disk —
you don't need to shell out to the real script for every case.
"""
import json
from pathlib import Path

from scripts.cost_tag_check import check_plan, missing_addresses

PLAN = Path("fixtures/plan.json")


def test_fixture_repeatable(capsys):
    for _ in range(2):
        assert check_plan(PLAN) == 1
        assert capsys.readouterr().out.splitlines() == [
            "aws_lambda_function.mls_feed_sync",
            "aws_s3_bucket.listing_media",
            "aws_s3_bucket.scratch",
        ]


def test_modified_copy(tmp_path, capsys):
    plan = json.loads(PLAN.read_text())
    for resource in plan["resource_changes"]:
        after = resource["change"]["after"]
        if after and "tags" in after:
            after["tags"] = {"landlord_account_id": "la-123"}
    copy = tmp_path / "copy.json"
    copy.write_text(json.dumps(plan))
    assert check_plan(copy) == 0
    assert not capsys.readouterr().out
    plan["resource_changes"].append({
        "address": "module.media.aws_sqs_queue.jobs",
        "change": {"actions": ["update"], "after": {"tags": None}},
    })
    copy.write_text(json.dumps(plan))
    assert check_plan(copy) == 1
    assert capsys.readouterr().out.strip() == "module.media.aws_sqs_queue.jobs"


def test_effective_tags_and_actions():
    after = {"tags": {"landlord_account_id": "la-1"}, "tags_all": None}
    change = {"actions": ["delete", "create"], "after": after}
    plan = {"resource_changes": [{"address": "test.x", "change": change}] * 2}
    for effective in [None, {}, {"landlord_account_id": "  "}]:
        after["tags_all"] = effective
        assert missing_addresses(plan) == ["test.x"]
    for action in ["read", "delete", "no-op"]:
        change["actions"] = [action]
        assert missing_addresses(plan) == []
