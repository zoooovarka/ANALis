from pathlib import Path
from detector import AnomalyDetector

import pandas as pd

csv_path = Path(__file__).parent.parent / "data" / "telemetry.csv"
data = pd.read_csv(csv_path)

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


# это тут зач
# class AnomalyDetector:
#     def __init__(self, data):
#         self.data = data

#     def detect_anomalies(self):
#         # Placeholder for anomaly detection logic
#         anomalies = self.data[self.data['temperature'] > 100]  # Example condition
#         return anomalies

#это базовые максимальные/минимальные показатели
#ес прочекать с помощью describe +- чето такое же и выйдет
# мягкий/консервативный детектор настраивается чисто по 3 параметрам
# поэтому все через 1 класс
detector = AnomalyDetector(60, 25, 8)


data["anomaly"] = detector.detect_anomalies(data)

flag = data["anomaly"] == 1
# print(data.loc[flag,["timestamp", "temperature", "voltage", "current"]])
# print("Всего отмечено измерений:", data["anomaly"].sum())
#пися попа кака

intervals = detector.find_intervals(data)

for start, end in intervals:
    print(f"Start: {start} <--> End: {end}")