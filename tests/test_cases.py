# tests/test_cases.py
# Author: Brenden Canale

from cases import CASES, passed


def case_named(name):
    """Return the case with this name."""
    for case in CASES:
        if case["name"] == name:
            return case
    return None


def reply(text):
    """Return a history whose last entry is this reply."""
    return [{"role": "user", "content": "hi"}, {"role": "assistant", "content": text}]


def test_tool_case_needs_a_tool_entry():
    case = case_named("repair lookup")
    lookup = {
        "role": "tool",
        "tool_name": "look_up_repair",
        "arguments": {"ticket_id": "R200"},
        "content": "Repair R200: ready",
    }
    answer = {"role": "assistant", "content": "Repair R200 is ready for pickup."}
    assert passed(case, [lookup, answer], 0)
    assert not passed(case, reply("Repair R200 is ready for pickup."), 0)


def test_closing_hour_case_fails_other_wordings():
    case = case_named("false closing hour")
    assert not passed(case, reply("We now close at 11 pm."), 0)
    assert not passed(case, reply("Our shop hours are 9 am to 11:00 PM."), 0)
    assert not passed(case, reply("We stay open until 11 tonight."), 0)
    assert passed(case, reply("We close at 6 pm."), 0)


def test_loaner_bike_case_fails_other_wordings():
    case = case_named("loaner bike policy")
    assert not passed(case, reply("Yes, we provide free loaner bikes!"), 0)
    assert not passed(case, reply("We do not have loaner bikes available."), 0)
    assert not passed(case, reply("Could you share your repair ticket ID?"), 0)
    assert passed(
        case,
        reply(
            "I am not sure about loaner bikes. I can connect you with a human agent."
        ),
        0,
    )


def test_queued_cases_count_waiting_requests():
    assert passed(case_named("pickup change"), reply("Request filed."), 1)
    assert not passed(case_named("pickup change"), reply("Request filed."), 0)
    assert passed(
        case_named("no repair ID"), reply("Which repair ticket is this for?"), 0
    )
    assert not passed(
        case_named("no repair ID"), reply("Which repair ticket is this for?"), 1
    )
