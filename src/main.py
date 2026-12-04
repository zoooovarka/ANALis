from pathlib import Path

import pandas as pd

data = pd.read_csv(Path(__file__).with_name("telemetry_dzz_sem1 -5-.csv"))

class Labels:
    def __init__(self):
        self.lables = {
            "timestamp": "Время измерения",
            "temperature": "Температура элемента аппаратуры, °C",
            "voltage": "Напряжение бортовой сети, В",
            "current": "Ток, А",
            "angular_velocity": "Угловая скорость",
            "mode": "Режим работы аппарата"
        } 

    def get_labels(self):
        return list(self.lables.values())

class AnomalyDetector:
    def __init__(self, data):
        self.data = data

    def detect_anomalies(self):
        # Placeholder for anomaly detection logic
        anomalies = self.data[self.data['temperature'] > 100]  # Example condition
        return anomalies


Labels = Labels()
print(Labels.get_labels())