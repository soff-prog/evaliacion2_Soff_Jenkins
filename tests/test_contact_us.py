import pytest

from src.page_objects.contact_us_page import ContactUsPage


@pytest.mark.parametrize(
    "first,last,email,comments,expect_success",
    [
        ("Alice", "Smith", "alice@example.com", "Hello there!", True),
        ("Bob", "Jones", "bob.jones@test.org", "Testing comments", True),
        ("Carol", "White", "not-an-email", "Should fail email", False),
    ],
)
def test_contact_form(driver, first, last, email, comments, expect_success):
    page = ContactUsPage(driver)
    page.load()
    page.fill_form(first, last, email, comments)
    page.submit_form()

    if expect_success:
        msg = page.get_success_message()
        assert "Thank You for your Message" in msg
    else:
        body = page.get_error_message()
        assert "Error" in body or "invalid" in body.lower()
