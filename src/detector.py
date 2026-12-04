import pandas as pd

class AnomalyDetector:
    def __init__(self, max_temperature, min_voltage, max_current):
        self.max_temperature = max_temperature
        self.min_voltage = min_voltage
        self.max_current = max_current

    def detect_anomalies(self, data):
        hot = data["temperature"] > self.max_temperature
        low_voltage = data["voltage"] < self.min_voltage
        high_current = data["current"] > self.max_current

        return (hot | low_voltage | high_current).astype(int)

    def find_intervals(self, data):
        intervals = []
        start = None
        end = None

        for time, anomaly in zip(data["timestamp"], data["anomaly"]):
            if anomaly == 1:
                if start is None:
                    start = time
                end = time

            elif start is not None:
                intervals.append([start, end])
                start = None

        if start is not None:
            intervals.append([start, end])

        return intervals
        