from datetime import datetime

from icalendar import Calendar, Event


def build_calendar(forecast_periods: list[dict], alerts: list[dict]) -> Calendar:
    calendar = Calendar()
    calendar.add("prodid", "-//Skylight Weather Plugin//")
    calendar.add("version", "2.0")
    calendar.add("x-wr-calname", "Weather")

    for period in forecast_periods:
        calendar.add_component(_forecast_event(period))
    for alert in alerts:
        calendar.add_component(_alert_event(alert))

    return calendar


def _forecast_event(period: dict) -> Event:
    event = Event()
    event.add("uid", f"forecast-{period['number']}@skylight-weather-plugin")
    event.add("dtstart", datetime.fromisoformat(period["startTime"]).date())
    event.add("dtend", datetime.fromisoformat(period["endTime"]).date())
    event.add(
        "summary",
        f"{period['name']}: {period['temperature']} deg{period['temperatureUnit']} {period['shortForecast']}",
    )
    event.add("description", period.get("detailedForecast", ""))
    return event


def _alert_event(alert: dict) -> Event:
    props = alert["properties"]
    onset = props.get("onset") or props.get("effective")
    ends = props.get("ends") or props.get("expires")

    event = Event()
    event.add("uid", f"{props['id']}@skylight-weather-plugin")
    event.add("dtstart", datetime.fromisoformat(onset))
    event.add("dtend", datetime.fromisoformat(ends))
    event.add("summary", f"WEATHER ALERT: {props['event']}")
    event.add("description", props.get("headline") or props.get("description", ""))
    return event
