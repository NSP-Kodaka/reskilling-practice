"""予定表プログラム

使い方:
    py review-target.py 2026-10-02     指定した日の予定を時刻順に表示する
    py review-target.py                今日の予定を表示する

同じフォルダの schedule.json を読む。
"""

import json
import sys
from datetime import datetime, timedelta, timezone


def load_schedule(path):
    """予定の一覧を JSON ファイルから読み込む。読めなければ理由を出して止まる。"""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"エラー: {path} が見つかりません。同じフォルダに置いてください。")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"エラー: {path} の中身が JSON として読めません（{e.lineno} 行目あたり）")
        sys.exit(1)

def pick_by_date(events, date):
    """指定した日（"2026-10-02" の形）の予定だけを、開始時刻の順に返す。"""
    picked = [ev for ev in events if ev["start"].startswith(date)]
    picked.sort(key=lambda ev: ev["start"])
    return picked


def format_event(event):
    """予定1件を1行の文字列にする。"""
    start = event["start"][11:16]
    end = event["end"][11:16]
    location = event.get("location", "（場所なし）")
    return f"{start}-{end}  {event['title']}  @{location}"


def main():
    if len(sys.argv) >= 2:
        date = sys.argv[1]
    else:
        date = datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d")

    events = load_schedule("schedule.json")
    todays = pick_by_date(events, date)

    print(f"{date} の予定 {len(todays)} 件")
    for ev in todays:
        print(format_event(ev))


if __name__ == "__main__":
    main()
