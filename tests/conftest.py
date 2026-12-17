import pytest
from framework.browser.browser import Browser
from framework.config.config_manager import ConfigManager
from framework.utils import logger


@pytest.fixture(scope="function", autouse=True)
def browser_setup():
    url = ConfigManager.get_instance().get_base_url()
    Browser.get_instance().go_to(url)
    yield
    Browser.get_instance().quit()
