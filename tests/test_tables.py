import logging
import pytest
from framework.config.config_manager import ConfigManager
from pages.elements_page import ElementsPage
from pages.main_page import MainPage

logger = logging.getLogger(__name__)


class TestTables:

    @pytest.mark.parametrize("user", ConfigManager.get_instance().get_users())
    def test_tables(self, user):
        logger.info('Старт теста: проверка Web tables')
        main_page = MainPage()
        elements_page = ElementsPage()

        assert main_page.is_opened(), 'Главная страница не открылась'

        logger.info('Шаг: открываем форму Web Tables')
        main_page.open_elements()
        elements_page.left_menu.click_web_tables_sidebar_button()
        assert elements_page.web_tables_form.is_opened(), 'Web Tables форма не открылась'

        logger.info('Шаг: открываем форму Registration Form')
        elements_page.web_tables_form.click_add_button()
        assert elements_page.registration_form.is_opened(), 'Registration form форма не открылась'

        logger.info('Шаг: закрываем форму регистрации, проверяем наличие нового пользователя в таблице')
        elements_page.registration_form.fill__form(user)
        elements_page.registration_form.submit_form()
        assert elements_page.web_tables_form.is_opened(), 'Web Tables форма не открылась'
        users = list(elements_page.web_tables_form.get_all_users())
        assert user in users, f"Пользователь с email {user.email} не найден в таблице"

        logger.info('Шаг: удаляем нового пользователя из таблицы, проверяем, что количество записей изменилось')
        elements_page.web_tables_form.delete_user(user)
        users_after_deletion = list(elements_page.web_tables_form.get_all_users())
        assert len(users) > len(users_after_deletion), f"Количество строк в таблице не уменьшилось после удаления пользователя {user.email}"
        assert user not in users_after_deletion, f"Пользователь с email {user.email} все еще присутствует в таблице после удаления"
        logger.info('Конец теста: проверка Web Tables')
