import json
import os


class DataUtil:
    @staticmethod
    def get_data_from_json(path):
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        full_path = os.path.join(base_dir, path)
        with open(full_path, 'r', encoding='utf-8') as json_file:
            return json.load(json_file)
