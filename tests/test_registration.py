import pytest
from pages.registration_page import RegistrationPage

# -------------------------------
# POSITIVE TEST CASE
# -------------------------------
def test_valid_registration(setup):
    driver = setup
    page = RegistrationPage(driver)

    page.enter_first_name("Lakshmaiah")
    page.enter_last_name("Kovuru")
    page.enter_email("lakshmaiah@gmail.com")
    page.select_gender()
    page.enter_mobile("9876543210")
    page.select_dob()
    page.enter_subject()
    page.select_hobby()
    page.upload_picture()
    page.enter_address()
    page.select_state_city()
    page.submit_form()

    assert "Thanks for submitting the form" in page.get_success_message()


# -------------------------------
# PARAMETERIZED NEGATIVE TEST: INVALID EMAIL
# -------------------------------
@pytest.mark.parametrize("invalid_email", [
    "abc",
    "abc@",
    "abc.com",
    "abc@gmail"
])
def test_invalid_email(setup, invalid_email):
    driver = setup
    page = RegistrationPage(driver)

    page.enter_first_name("Test")
    page.enter_last_name("User")
    page.enter_email(invalid_email)
    page.select_gender()
    page.enter_mobile("9876543210")
    page.submit_form()

    assert "Thanks for submitting the form" not in driver.page_source


# -------------------------------
# PARAMETERIZED NEGATIVE TEST: INVALID MOBILE
# -------------------------------
@pytest.mark.parametrize("invalid_mobile", [
    "123",          # too short
    "abcdefghij"    # non-numeric
])
def test_invalid_mobile(setup, invalid_mobile):
    driver = setup
    page = RegistrationPage(driver)

    page.enter_first_name("Test")
    page.enter_last_name("User")
    page.enter_email("test@gmail.com")
    page.select_gender()
    page.enter_mobile(invalid_mobile)
    page.submit_form()

    assert "Thanks for submitting the form" not in driver.page_source


# -------------------------------
# NEGATIVE TEST: MISSING MANDATORY FIELDS
# -------------------------------
def test_missing_mandatory_fields(setup):
    driver = setup
    page = RegistrationPage(driver)

    page.submit_form()

    assert "Thanks for submitting the form" not in driver.page_source


# -------------------------------
# BEHAVIOR TEST: MOBILE > 10 DIGITS (AUTO-TRIM)
# -------------------------------
def test_mobile_more_than_10_digits_trimmed(setup):
    driver = setup
    page = RegistrationPage(driver)

    page.enter_first_name("Test")
    page.enter_last_name("User")
    page.enter_email("test@gmail.com")
    page.select_gender()
    page.enter_mobile("123456789012")  # more than 10 digits
    page.submit_form()

    # Application trims to 10 digits and submits successfully
    assert "Thanks for submitting the form" in driver.page_source
