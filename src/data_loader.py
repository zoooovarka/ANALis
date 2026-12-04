import pandas as pd

class DataLoader:
    def __init__(self, file_path: str):
        """Класс для загрузки данных из CSV файла"""
        self.file_path = file_path
        self.required_columns = {"timestamp", "temperature", "voltage", "current", "angular_velocity", "mode"}

    def validate_structure(self, data: pd.DataFrame) -> bool:
        """Проверяет структуру данных на наличие необходимых столбцов"""
        if not self.required_columns.issubset(data.columns):
            raise ValueError(f"Недостающие столбцы: {self.required_columns - set(data.columns)}")
        if data.empty:
            raise ValueError("Данные пусты")
        return True

    def convert_timestamps(self, data: pd.DataFrame) -> pd.DataFrame:
        """Пересчитывает временные метки относительно первой записи"""
        data['timestamp'] = pd.to_datetime(data['timestamp'], errors='coerce')

        if data['timestamp'].isnull().any():
            raise ValueError("Некорректные временные метки в данных")
        return data
    
    def load_data(self) -> pd.DataFrame:
        """Загружает данные из CSV файла и проверяет их структуру"""
        try:
            data = pd.read_csv(self.file_path)
            self.validate_structure(data)

            data = self.convert_timestamps(data)
            return data
        except FileNotFoundError as e:
            raise FileNotFoundError(f"Файл {self.file_path} не найден") from e
        except pd.errors.EmptyDataError as e:
            raise ValueError(f"Нет данных: {self.file_path} пуст") from e
        except pd.errors.ParserError as e:
            raise ValueError(f"Ошибка парсинга: {self.file_path} не удалось разобрать") from e