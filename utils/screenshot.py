from pathlib import Path
from playwright.sync_api import Page


def capture_screenshot(page: Page, file_path: Path):
    screenshot_dir = (Path(__file__).resolve().parent.parent / "reports" / "screenshots")
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    screenshot_path = screenshot_dir / f"{file_path}.png"
    page.screenshot(path=str(screenshot_path), full_page=True)
    return screenshot_path
