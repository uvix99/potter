from system import (
    tell_time,
    tell_date,
    battery_status,
)


def handle_system(command):

    if "time" in command:
        tell_time()
        return True

    elif "date" in command or "today" in command:
        tell_date()
        return True

    elif "battery" in command:
        battery_status()
        return True

    return False