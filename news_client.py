from dataclasses import dataclass
import trafilatura
from config import HTTP_TIMEOUT_SECONDS, USER_AGENT

@dataclass
class ArticleResult:
    url: str
    text: str = ""
    title: str | None = None
    publish_date: str | None = None


class NewsClient:
    def fetch(self, url: str) -> ArticleResult:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(user_agent=USER_AGENT)
            try:
                page.goto(url, timeout=HTTP_TIMEOUT_SECONDS * 1000, wait_until="domcontentloaded")
                page.wait_for_timeout(1500)  # let late page load
                html = page.content()
            finally:
                browser.close()
        text, title, date = self._extract_page_data(html, url)
        return ArticleResult(url=url, text=text, title=title, publish_date=date)

    @staticmethod
    def _extract_page_data(html: str, url: str) -> tuple[str, str | None, str | None]:
        body = trafilatura.extract(html, url=url, favor_recall=True, include_comments=False, include_tables=True) or ""
        title = None
        publish_date = None
        try:
            meta = trafilatura.extract_metadata(html, default_url=url)
            if meta:
                title = meta.title
                publish_date = meta.date
        except Exception:
            pass
        return body.strip(), title, publish_date
