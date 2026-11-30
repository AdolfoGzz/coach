from datetime import datetime, timedelta

from coach.events import ChatMessage

from harness import ATHLETE_CHAT_ID, STRANGER_CHAT_ID, TZ, Harness


def test_athlete_message_gets_a_reply_and_both_are_logged(harness: Harness) -> None:
    harness.coach.handle(ChatMessage(chat_id=ATHLETE_CHAT_ID, text="Legs feel heavy today"))

    assert len(harness.telegram.sent) == 1
    reply = harness.telegram.sent[0]
    assert reply.chat_id == ATHLETE_CHAT_ID
    assert reply.text

    log = harness.log_text("2026-12-01")
    assert "09:30 athlete: Legs feel heavy today" in log
    assert f"09:30 coach: {reply.text}" in log
    assert log.index("athlete:") < log.index("coach:")


def test_message_from_another_chat_is_ignored_and_not_logged(harness: Harness) -> None:
    harness.coach.handle(ChatMessage(chat_id=STRANGER_CHAT_ID, text="hello bot"))

    assert harness.telegram.sent == []
    assert not (harness.data_dir / "log").exists()


def test_later_exchanges_append_without_touching_earlier_entries(harness: Harness) -> None:
    harness.coach.handle(ChatMessage(chat_id=ATHLETE_CHAT_ID, text="Morning run done"))
    before = harness.log_text("2026-12-01")

    harness.clock.advance(timedelta(hours=3))
    harness.coach.handle(ChatMessage(chat_id=ATHLETE_CHAT_ID, text="Knee is fine"))
    after = harness.log_text("2026-12-01")

    assert after.startswith(before)
    added = after[len(before):]
    assert "12:30 athlete: Knee is fine" in added
    assert "12:30 coach: " in added


def test_log_day_follows_the_clock_across_midnight(harness: Harness) -> None:
    harness.clock.set(datetime(2026, 12, 1, 23, 59, tzinfo=TZ))
    harness.coach.handle(ChatMessage(chat_id=ATHLETE_CHAT_ID, text="Late stretch"))

    harness.clock.set(datetime(2026, 12, 2, 0, 1, tzinfo=TZ))
    harness.coach.handle(ChatMessage(chat_id=ATHLETE_CHAT_ID, text="Can't sleep"))

    first_day = harness.log_text("2026-12-01")
    second_day = harness.log_text("2026-12-02")
    assert "23:59 athlete: Late stretch" in first_day
    assert "Can't sleep" not in first_day
    assert "00:01 athlete: Can't sleep" in second_day
    assert "Late stretch" not in second_day


def test_multiline_message_stays_one_log_entry(harness: Harness) -> None:
    harness.coach.handle(ChatMessage(chat_id=ATHLETE_CHAT_ID, text="Two things:\n- knee\n- sleep"))

    log = harness.log_text("2026-12-01")
    assert "- 09:30 athlete: Two things:\n  - knee\n  - sleep\n" in log
