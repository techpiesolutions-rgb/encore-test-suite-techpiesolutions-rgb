from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


WAIT_SECONDS = 20
EVENT_TEST_ID = "event-card-evt-01"


def by_resource_id(resource_id):
    return (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().resourceId("{resource_id}")')


def test_save10_discount():
    options = UiAutomator2Options()
    driver = webdriver.Remote("http://localhost:4723/wd/hub", options=options)

    try:
        wait = WebDriverWait(driver, WAIT_SECONDS)
        wait.until(
            EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Continue as Guest"))
        ).click()

        wait.until(
            EC.presence_of_element_located(
                (
                    AppiumBy.ANDROID_UIAUTOMATOR,
                    'new UiScrollable(new UiSelector().resourceId("event-list").scrollable(true))'
                    f'.scrollIntoView(new UiSelector().resourceId("{EVENT_TEST_ID}"))',
                )
            )
        ).click()

        wait.until(EC.presence_of_element_located(by_resource_id("select-seat-button"))).click()
        wait.until(EC.presence_of_element_located(by_resource_id("seat-A1"))).click()
        wait.until(EC.presence_of_element_located(by_resource_id("seat-B1"))).click()
        wait.until(
            EC.presence_of_element_located(by_resource_id("seat-selection-continue-button"))
        ).click()

        code_field = wait.until(
            EC.presence_of_element_located(by_resource_id("discount-code-input"))
        )
        code_field.send_keys("save10")
        wait.until(
            EC.presence_of_element_located(by_resource_id("discount-apply-button"))
        ).click()

        payment_text = wait.until(
            EC.presence_of_element_located(by_resource_id("discount-summary"))
        ).text
        assert "10%" in payment_text
        assert "VIP" not in payment_text

        wait.until(
            EC.presence_of_element_located(by_resource_id("discount-continue-button"))
        ).click()
        wait.until(
            EC.presence_of_element_located(by_resource_id("payment-pay-button"))
        ).click()
    finally:
        driver.quit()
