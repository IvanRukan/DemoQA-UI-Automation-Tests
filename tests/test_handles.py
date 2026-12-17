import logging
from framework.browser.browser import Browser
from pages.alert_windows_page import AlertsWindowsPage
from pages.main_page import MainPage
from pages.sample_page import SamplePage

logger = logging.getLogger(__name__)


class TestHandles:

    def test_handles(self):
        logger.info('Старт теста: проверка Handles')
        main_page = MainPage()
        alerts_windows_page = AlertsWindowsPage()
        sample_page = SamplePage()

        assert main_page.is_opened(), 'Главная страница не открылась'

        logger.info('Шаг: открываем форму Browser Windows')
        main_page.open_alerts()
        alerts_windows_page.left_menu.click_browser_windows_sidebar_button()
        assert alerts_windows_page.browser_windows_form.is_opened(), 'Страница с формой Browser Windows не открылась'

        logger.info('Шаг: открываем новую вкладку Sample Page')
        old_handles = Browser.get_instance().get_window_handles()
        alerts_windows_page.browser_windows_form.click_new_tab_button()
        new_handle = Browser.get_instance().wait_for_new_window(old_handles)
        Browser.get_instance().switch_to_window(new_handle)
        assert sample_page.is_opened(), 'Sample page не открылась'

        logger.info('Шаг: закрываем вкладку и возвращаемся в Browser Windows')
        Browser.get_instance().close_current_window()
        Browser.get_instance().switch_to_window(old_handles[0])
        assert alerts_windows_page.browser_windows_form.is_opened(), 'Страница с формой Browser Windows не открылась'

        logger.info('Шаг: открываем форму Links')
        alerts_windows_page.left_menu.click_elements_sidebar_button()
        alerts_windows_page.left_menu.click_links_sidebar_button()
        assert alerts_windows_page.links_form.is_opened(), 'Страница с формой Links не открылась'

        logger.info('Шаг: открываем новую вкладку с главной страницей')
        old_handles = Browser.get_instance().get_window_handles()
        alerts_windows_page.links_form.click_home_link()
        new_handle = Browser.get_instance().wait_for_new_window(old_handles)
        Browser.get_instance().switch_to_window(new_handle)
        assert main_page.is_opened(), 'Главная страница не открылась'

        logger.info('Шаг: переключаемся на прошлую вкладку с Links')
        Browser.get_instance().switch_to_window(old_handles[0])
        assert alerts_windows_page.links_form.is_opened(), 'Страница с формой Links не открылась'
        logger.info('Конец теста: проверка Handles')
