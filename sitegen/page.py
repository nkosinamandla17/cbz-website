"""The description of a single page of the site."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    filename: str  # output file, e.g. "banking.html"
    title: str     # <title> text
    label: str     # navigation label
    body: str      # HTML between the header and the footer

    @property
    def id(self):
        """Hash-route id in the single-file site."""
        return "home" if self.filename == "index.html" else self.filename.removesuffix(".html")
