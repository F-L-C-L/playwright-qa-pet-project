import pytest

from data.users import STANDARD_USER, LOCKED_OUT_USER, INVALID_USER


@pytest.mark.ui
@pytest.mark.smoke
def test_successful_login(login_page, inventory_page):
    login_page.open_login_page()

    login_page.login(
        STANDARD_USER["username"],
        STANDARD_USER["password"],
    )

    inventory_page.should_be_opened()


@pytest.mark.ui
@pytest.mark.regression
def test_locked_out_user_cannot_login(login_page):
    login_page.open_login_page()

    login_page.login(
        LOCKED_OUT_USER["username"],
        LOCKED_OUT_USER["password"],
    )

    login_page.should_show_error("Sorry, this user has been locked out")


@pytest.mark.ui
@pytest.mark.regression
def test_invalid_user_cannot_login(login_page):
    login_page.open_login_page()

    login_page.login(
        INVALID_USER["username"],
        INVALID_USER["password"],
    )

    login_page.should_show_error("Username and password do not match")