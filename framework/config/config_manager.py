from framework.utils.data_util import DataUtil
from models.alerts import AlertsData
from models.browser_config import BrowserConfig, BrowserName, PageLoadStrategy
from models.generation_config import GenerationConfig
from models.iframe import IframeData
from models.logging_config import LoggingConfig
from models.user import User


class ConfigManager:
    _instance = None

    def __init__(self):
        if ConfigManager._instance is not None:
            raise RuntimeError("ConfigManager синглтон. Используйте get_instance().")
        self._load_configs()

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def _load_configs(self):
        config_path = "configs/config.json"
        test_data_path = "test_data/test_data.json"
        self._config = DataUtil.get_data_from_json(config_path)
        self._test_data = DataUtil.get_data_from_json(test_data_path)

    def get_browser_config(self):
        active_name = self._config.get("active_browser", "chrome")
        data = self._config["browsers"].get(active_name, {})
        window = data.get("window", {})
        config_data = {
            "browser": BrowserName(active_name),
            "incognito": data.get("incognito", True),
            "lang": data.get("lang", "en-Us"),
            "maximize": window.get("maximize", True),
            "width": window.get("width", 1920),
            "height": window.get("height", 1080),
            "page_load_strategy": PageLoadStrategy(data.get("page_load_strategy", "normal"))
        }
        return BrowserConfig(**config_data)

    def get_timeout(self):
        return self._config.get("wait_timeout", 10)

    def get_base_url(self):
        return self._config.get("base_url", "https://demoqa.com/")

    def get_logging_config(self):
        return LoggingConfig(**self._config.get("logging", {}))

    def get_generation_config(self):
        return GenerationConfig(**self._config.get("generation", {}))

    def get_users(self):
        users_data = self._test_data.get("users", [])
        return [User(**data) for data in users_data]

    def get_alert_data(self):
        data = self._test_data.get("alert_data", {})
        return AlertsData(**data)

    def get_iframe_data(self):
        data = self._test_data.get("iframe_data", {})
        return IframeData(**data)
