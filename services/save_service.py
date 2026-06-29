import os
import json

class SaveService:
    @staticmethod
    def save(path, data):
        os.makedirs(os.path.dirname(path), exist_ok=True)

        try:
            with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
        except OSError as error:
            raise OSError(f"Failed to save data: {error}")

    @staticmethod
    def load(path):
        if not os.path.exists(path):
            return {}

        try:
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return {}
        except json.JSONDecodeError:
            return {}
        except OSError as error:
            raise OSError(f"Failed to load data: {error}")