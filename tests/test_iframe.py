import logging
from framework.config.config_manager import ConfigManager
from pages.alert_windows_page import AlertsWindowsPage
from pages.main_page import MainPage

logger = logging.getLogger(__name__)


class TestIFrame:

    def test_iframe(self):
        logger.info('Старт теста: проверка Iframe')
        main_page = MainPage()
        alerts_windows_page = AlertsWindowsPage()

        iframe_data = ConfigManager.get_instance().get_iframe_data()

        assert main_page.is_opened(), 'Главная страница не открылась'

        logger.info('Шаг: Открываем форму Nested Frames, проверяем надписи внутри фреймов')
        main_page.open_alerts()
        alerts_windows_page.left_menu.click_nested_frames_sidebar_button()
        assert alerts_windows_page.nested_frames_form.is_opened(), 'Форма Nested Frames не открылась'
        assert alerts_windows_page.nested_frames_form.get_parent_frame_text() == iframe_data.parent_frame_text, f'Текст отличается от {iframe_data.parent_frame_text}'
        assert alerts_windows_page.nested_frames_form.get_child_frame_text() == iframe_data.child_frame_text, f'Текст отличается от {iframe_data.child_frame_text}'

        logger.info('Шаг: Открываем форму Frames, проверяем надписи внутри фреймов')
        alerts_windows_page.left_menu.click_frames_sidebar_button()
        assert alerts_windows_page.frames_form.is_opened(), 'Форма Frames не открылась'
        top_frame_text =  alerts_windows_page.frames_form.get_top_frame_text()
        bottom_frame_text = alerts_windows_page.frames_form.get_bottom_frame_text()
        assert top_frame_text == bottom_frame_text, 'Текс в верхнем и нижнем фреймах не равны'
        logger.info('Конец теста: проверка Iframe')
