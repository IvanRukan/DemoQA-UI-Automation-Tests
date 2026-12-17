from contextlib import contextmanager
from framework.browser.browser_factory import BrowserFactory
from framework.browser.frames import Frames
from framework.browser.tabs import Tabs
from framework.config.config_manager import ConfigManager
from framework.browser.waits import Waits
from framework.browser.actions import Actions
from framework.browser.navigation import Navigation
from framework.browser.alerts import Alerts


class Browser:
    _instance = None

    def __init__(self):
        if Browser._instance is not None:
            raise RuntimeError("Browser синглтон. Используйте get_instance().")
        config_manager = ConfigManager.get_instance()
        browser_config = config_manager.get_browser_config()
        self.driver = BrowserFactory.get_browser(browser_config)
        self.timeout = config_manager.get_timeout()

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def quit(self):
        self.driver.quit()
        Browser._instance = None

    def go_to(self, url):
        Navigation.go_to(self.driver, url)


    def wait_for_visible(self, locator):
        return Waits.visibility(self.driver, locator, self.timeout)

    def wait_for_clickable(self, locator):
        return Waits.clickable(self.driver, locator, self.timeout)

    def click(self, locator):
        Actions.click(self.driver, locator, self.timeout)

    def type(self, locator, text):
        Actions.type(self.driver, locator, text, self.timeout)

    def wait_for_invisibility(self, locator):
        return Waits.invisibility(self.driver, locator, self.timeout)

    def is_displayed(self, locator):
        return Actions.is_displayed(self.driver, locator, self.timeout)

    def accept_alert(self):
        return Alerts.accept(self.driver, self.timeout)

    def get_alert_text(self):
        return Alerts.get_text(self.driver, self.timeout)

    def send_keys_to_alert(self, text):
        return Alerts.send_keys(self.driver, text, self.timeout)

    def switch_to_frame_by_element(self, frame_locator):
        Frames.switch_to_frame_by_element(self.driver, frame_locator, self.timeout)

    def switch_to_default_content(self):
        Frames.switch_to_default_content(self.driver)

    def get_text_ensured(self, locator):
        return Actions.get_text_ensured(self.driver, locator, self.timeout)

    def find_elements_visible(self, locator):
        return Actions.get_elements_visible(self.driver, locator, self.timeout)

    def get_window_handles(self):
        return Tabs.get_window_handles(self.driver)

    def switch_to_window(self, handle):
        Tabs.switch_to_window(self.driver, handle)

    def close_current_window(self):
        Tabs.close_current_window(self.driver)

    def wait_for_new_window(self, old_handles):
        new_handle = Tabs.wait_for_new_window(self.driver, self.timeout, old_handles)
        return new_handle

    @contextmanager
    def frame_scope(self, frame_locator):
        try:
            self.switch_to_frame_by_element(frame_locator)
            yield
        finally:
            self.switch_to_default_content()
