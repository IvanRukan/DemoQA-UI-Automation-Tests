import logging
from framework.browser.browser import Browser
from framework.config.config_manager import ConfigManager
from framework.utils.string_generator import StringGenerator
from pages.alert_windows_page import AlertsWindowsPage
from pages.main_page import MainPage

logger = logging.getLogger(__name__)


class TestAlerts:

    def test_alerts(self):
        logger.info('Старт теста: проверка Alerts')
        main_page = MainPage()
        alerts_windows_page = AlertsWindowsPage()
        alert_data = ConfigManager.get_instance().get_alert_data()

        assert main_page.is_opened(), 'Главная страница не открылась'

        logger.info('Шаг: открываем форму Alerts')
        main_page.open_alerts()
        assert alerts_windows_page.is_opened(), 'Страница Alerts, Frame & Windows не открылась'
        alerts_windows_page.left_menu.click_alerts_sidebar()
        assert alerts_windows_page.alerts_form.is_opened(), 'Форма alerts не появилась'

        logger.info(f'Шаг: нажимаем на кнопку {alert_data.alert_button_text}')
        alerts_windows_page.alerts_form.click_alert_button_to_see_alert()
        assert Browser.get_instance().get_alert_text() == alert_data.alert_button_text, f'Alert с {alert_data.alert_button_text} не появился'
        Browser.get_instance().accept_alert()

        logger.info(f'Шаг: закрываем Alert с текстом {alert_data.alert_button_text}')
        assert alerts_windows_page.alerts_form.is_opened(), 'Alert не закрылся'

        logger.info(f'Шаг: нажимаем на кнопку {alert_data.confirm_alert_text}')
        alerts_windows_page.alerts_form.click_confirm_alert_button()
        assert Browser.get_instance().get_alert_text() == alert_data.confirm_alert_text, f'Alert с {alert_data.confirm_alert_text} не появился'

        logger.info(f'Шаг: закрываем Alert с текстом {alert_data.confirm_alert_text}')
        Browser.get_instance().accept_alert()
        assert alerts_windows_page.alerts_form.is_opened(), 'Alert не закрылся'
        assert alerts_windows_page.alerts_form.get_confirm_result() == alert_data.confirm_result_text, f'Надпись не соответствует {alert_data.confirm_result_text}'

        logger.info(f'Шаг: нажимаем на кнопку {alert_data.prompt_alert_text}')
        alerts_windows_page.alerts_form.click_prompt_box_button()
        assert Browser.get_instance().get_alert_text() == alert_data.prompt_alert_text, f'Alert с {alert_data.prompt_alert_text} не появился'

        logger.info(f'Шаг: вводим случайно сгенерированный текст, закрываем Alert с текстом {alert_data.prompt_alert_text}')
        length = ConfigManager.get_instance().get_generation_config().random_string_length
        random_text = StringGenerator.random_string(length)
        Browser.get_instance().send_keys_to_alert(random_text)

        assert alerts_windows_page.alerts_form.is_opened(), 'Alert не закрылся'
        assert alerts_windows_page.alerts_form.get_prompt_result(alert_data.prompt_result_prefix) == random_text, 'Появившийся текст не соответствует введенному в алерт'
        logger.info('Конец теста: проверка Alerts')
