import json
from datetime import datetime


def iso_to_millis(iso_time):
    """
    Converts ISO 8601 timestamp to milliseconds since Unix epoch
    """
    dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
    return int(dt.timestamp() * 1000)


# IMPLEMENT: parse format 1
def parse_data_1(data):
    return {
        "deviceId": data["deviceId"],
        "timestamp": data["timestamp"],
        "telemetry": data["telemetry"]
    }


# IMPLEMENT: parse format 2
def parse_data_2(data):
    return {
        "deviceId": data["device"],
        "timestamp": iso_to_millis(data["time"]),
        "telemetry": data["values"]
    }


if __name__ == "__main__":
    with open("data-1.json") as f:
        data1 = json.load(f)

    with open("data-2.json") as f:
        data2 = json.load(f)

    result1 = parse_data_1(data1)
    result2 = parse_data_2(data2)

    print("Parsed data-1:", result1)
    print("Parsed data-2:", result2)
