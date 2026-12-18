
from datetime import datetime
from zoneinfo import ZoneInfo


def get_current_datetime() -> str:
    """Return current date and time in Tashkent timezone."""

    now = datetime.now(ZoneInfo("Asia/Tashkent"))

    return now.strftime(
        "Date: %d-%m-%Y\n"
        "Time: %H:%M:%S\n"
        "Day: %A\n"
        "Timezone: Asia/Tashkent (UTC+5)"
    )
