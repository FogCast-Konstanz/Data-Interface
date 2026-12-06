"""Import the local real-data snapshot into a development InfluxDB bucket."""

from datetime import timezone
from email.utils import parsedate_to_datetime
import gzip
import json
import os
import sys

from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS


def main(snapshot_path: str) -> None:
    url = os.environ["INFLUXDB_URL"]
    token = os.environ["INFLUXDB_TOKEN"]
    org = os.getenv("INFLUXDB_ORG", "FogCast")
    bucket = os.getenv("INFLUXDB_BUCKET", "WeatherData")

    with gzip.open(snapshot_path, "rt", encoding="utf-8") as snapshot_file:
        records = json.load(snapshot_file)

    client = InfluxDBClient(url=url, token=token, org=org, timeout=300_000)
    write_api = client.write_api(write_options=SYNCHRONOUS)
    batch: list[Point] = []
    written = 0

    try:
        for record in records:
            timestamp = parsedate_to_datetime(record["time"]).astimezone(timezone.utc)
            point = Point("weather_station")
            for field in ("temperature", "humidity", "water_temperature"):
                value = record.get(field)
                if isinstance(value, (int, float)):
                    point.field(field, float(value))
            point.time(timestamp)
            batch.append(point)

            if len(batch) >= 2000:
                write_api.write(bucket=bucket, org=org, record=batch)
                written += len(batch)
                batch.clear()
                if written % 20_000 == 0:
                    print(f"Imported {written:,} station records", flush=True)

        if batch:
            write_api.write(bucket=bucket, org=org, record=batch)
            written += len(batch)
    finally:
        write_api.close()
        client.close()

    print(f"Import complete: {written:,} station records into {org}/{bucket}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python import_station_snapshot.py SNAPSHOT.json.gz")
    main(sys.argv[1])
