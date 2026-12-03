import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


def load_schedule():
    schedule_path = Path(__file__).resolve().with_name("schedule.json")
    try:
        with schedule_path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("schedule.json が見つかりません。同じフォルダに配置してください。")
        return None
    except json.JSONDecodeError:
        print("schedule.json のJSON形式が正しくありません。")
        return None


def filter_by_date(schedule, date_text):
    events = [
        event for event in schedule
        if event["start"].startswith(date_text)
    ]
    return sorted(events, key=lambda event: event["start"])


def format_event(event):
    start = datetime.fromisoformat(event["start"]).strftime("%H:%M")
    end = datetime.fromisoformat(event["end"]).strftime("%H:%M")
    location = f' @{event.get("location") or "（場所なし）"}'
    return f'{start}-{end} {event["title"]}{location}'


def main():
    if len(sys.argv) > 2:
        print("日付は1つだけ指定してください。")
        return

    if len(sys.argv) == 2:
        date_text = sys.argv[1]
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
        except ValueError:
            print("日付は YYYY-MM-DD の形式で指定してください。")
            return
    else:
        japan_time = datetime.now(timezone.utc) + timedelta(hours=9)
        date_text = japan_time.strftime("%Y-%m-%d")

    schedule = load_schedule()
    if schedule is None:
        return

    events = filter_by_date(schedule, date_text)
    print(f"{date_text} の予定 {len(events)} 件")
    for event in events:
        print(format_event(event))


if __name__ == "__main__":
    main()
