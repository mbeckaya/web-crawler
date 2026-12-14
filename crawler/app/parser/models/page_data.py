from dataclasses import dataclass, field


@dataclass
class PageData:
    title: str = ""
    description: str = ""
    headline: str = ""
    language: str = "en"
    links: list[str] = field(default_factory=list)
    images: list[str] = field(default_factory=list)