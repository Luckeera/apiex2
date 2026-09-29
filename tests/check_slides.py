from pathlib import Path
from time import sleep

from playwright.sync_api import sync_playwright
from playwright.sync_api import Error as PlaywrightError


DIST = Path(__file__).resolve().parents[1] / "dist"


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


def main() -> None:
    errors: list[str] = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True,
            executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        )
        page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
        goto_with_retry(page, (DIST / "apiex-no-code.html").as_uri())

        slides = page.locator("svg[data-marpit-svg]")
        count = slides.count()
        assert count == 22, f"Esperados 22 slides, encontrados {count}."

        overflow = page.locator("section").evaluate_all(
            "els => els.map((el, i) => ({slide: i + 1, width: el.scrollWidth - el.clientWidth, height: el.scrollHeight - el.clientHeight})).filter(x => x.width > 1 || x.height > 1)"
        )
        assert not overflow, f"Conteúdo excedendo os limites dos slides: {overflow}"

        for slide_number in (1, 11, 15, 18):
            slides.nth(slide_number - 1).screenshot(path=str(DIST / f"slide-{slide_number:02d}-preview.png"))

        assert not errors, f"Erros no console do deck: {errors}"
        browser.close()

    print("OK: 22 slides validados, sem overflow e sem erros de console.")


if __name__ == "__main__":
    main()
