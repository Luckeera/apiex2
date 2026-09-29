from datetime import date, timedelta
from pathlib import Path
from time import sleep

from playwright.sync_api import sync_playwright
from playwright.sync_api import Error as PlaywrightError


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


def assert_no_console_errors(errors: list[str], app_name: str) -> None:
    if errors:
        raise AssertionError(f"Erros no console de {app_name}: {errors}")


def goto_with_retry(page, url: str) -> None:
    for attempt in range(3):
        try:
            page.goto(url)
            page.wait_for_load_state("networkidle")
            return
        except PlaywrightError:
            if attempt == 2:
                raise
            sleep(0.35)


def test_mural(browser) -> None:
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    errors: list[str] = []
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    goto_with_retry(page, (ROOT / "demos" / "mural-estudos" / "index.html").as_uri())
    page.evaluate("localStorage.clear()")
    page.reload()
    page.wait_for_load_state("networkidle")

    assert page.locator("#stat-pending").inner_text() == "3"
    assert page.locator("#stat-done").inner_text() == "1"

    page.get_by_role("button", name="Nova atividade").click()
    page.locator('[name="title"]').fill("Apresentação APIEX")
    page.locator('[name="subject"]').fill("Tecnologia")
    page.locator('[name="dueDate"]').fill((date.today() + timedelta(days=5)).isoformat())
    page.locator('[name="priority"]').select_option("high")
    page.locator('[name="notes"]').fill("Ensaiar a demonstração com o grupo.")
    page.get_by_role("button", name="Salvar atividade").click()
    page.get_by_text("Apresentação APIEX", exact=True).wait_for()
    assert page.locator("#stat-pending").inner_text() == "4"

    task = page.locator(".task-item", has_text="Apresentação APIEX")
    task.locator(".task-check").check()
    assert page.locator("#stat-done").inner_text() == "2"

    page.locator("#search-input").fill("APIEX")
    assert page.locator(".task-item").count() == 1
    page.locator("#search-input").fill("")
    page.screenshot(path=str(DIST / "mural-estudos-preview.png"), full_page=True)
    assert_no_console_errors(errors, "mural")
    page.close()


def test_copa(browser) -> None:
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    errors: list[str] = []
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    goto_with_retry(page, (ROOT / "demos" / "copa-escola" / "index.html").as_uri())
    page.evaluate("localStorage.clear()")
    page.reload()
    page.wait_for_load_state("networkidle")

    quarter_inputs = page.locator('[data-stage="quarter"]')
    assert quarter_inputs.count() == 8
    quarter_inputs.nth(4).fill("1")
    quarter_inputs.nth(5).fill("0")
    quarter_inputs.nth(6).fill("2")
    quarter_inputs.nth(7).fill("1")
    page.get_by_role("button", name="Salvar quartas de final").click()

    semi_inputs = page.locator('[data-stage="semi"]')
    assert semi_inputs.count() == 4
    assert semi_inputs.nth(0).is_enabled()
    semi_inputs.nth(0).fill("2")
    semi_inputs.nth(1).fill("0")
    semi_inputs.nth(2).fill("1")
    semi_inputs.nth(3).fill("3")
    page.get_by_role("button", name="Salvar semifinais").click()

    final_inputs = page.locator('[data-stage="final"]')
    assert final_inputs.nth(0).is_enabled()
    final_inputs.nth(0).fill("2")
    final_inputs.nth(1).fill("1")
    page.get_by_role("button", name="Salvar final").click()
    page.locator("#champion-name").wait_for(state="visible")
    assert page.locator("#champion-name").inner_text() == "AURORA"

    page.screenshot(path=str(DIST / "copa-escola-preview.png"), full_page=True)
    assert_no_console_errors(errors, "copa")
    page.close()


def test_mobile_layout(browser) -> None:
    page = browser.new_page(viewport={"width": 390, "height": 844})
    for path in ("mural-estudos", "copa-escola"):
        goto_with_retry(page, (ROOT / "demos" / path / "index.html").as_uri())
        assert page.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth")
    page.close()


def main() -> None:
    DIST.mkdir(exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True,
            executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        )
        test_mural(browser)
        test_copa(browser)
        test_mobile_layout(browser)
        browser.close()
    print("OK: mural, copa e layouts móveis validados sem erros de console.")


if __name__ == "__main__":
    main()
