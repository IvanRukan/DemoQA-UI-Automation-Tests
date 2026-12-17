from dataclasses import dataclass
from enum import StrEnum


class PageLoadStrategy(StrEnum):
    NORMAL = "normal"
    EAGER = "eager"
    NONE = "none"


class BrowserName(StrEnum):
    CHROME = "chrome"
    FIREFOX = "firefox"


@dataclass
class BrowserConfig:
    browser: BrowserName
    incognito: bool
    lang: str
    maximize: bool
    width: int
    height: int
    page_load_strategy: PageLoadStrategy
