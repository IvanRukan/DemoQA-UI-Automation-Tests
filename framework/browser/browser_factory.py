from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from models.browser_config import BrowserName


class BrowserFactory:
    @staticmethod
    def get_browser(config):
        browser_name = config.browser
        incognito = config.incognito
        lang = config.lang
        maximize = config.maximize
        width = config.width
        height = config.height
        page_load_strategy = config.page_load_strategy

        if browser_name == BrowserName.CHROME:
            options = ChromeOptions()
            if incognito:
                options.add_argument('--incognito')
            options.add_argument(f'--lang={lang}')
            options.set_capability('pageLoadStrategy', page_load_strategy.value)
            if maximize:
                options.add_argument('--start-maximized')
            else:
                options.add_argument(f'--window-size={width},{height}')
            return webdriver.Chrome(options=options)

        elif browser_name == BrowserName.FIREFOX:
            options = FirefoxOptions()
            if incognito:
                options.add_argument('-private')
            options.set_preference("intl.accept_languages", lang)
            options.set_capability("pageLoadStrategy", page_load_strategy.value)
            options.add_argument(f'--width={width}')
            options.add_argument(f'--height={height}')
            return webdriver.Firefox(options=options)

        else:
            raise ValueError(f'Браузер "{browser_name}" не поддерживается. Допустимы только chrome и firefox.')