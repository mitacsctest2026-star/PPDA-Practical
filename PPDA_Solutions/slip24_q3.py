# Slip 24 - Question 3: Extract and save URLs from a web page
from html.parser import HTMLParser
from urllib.parse import urljoin
from urllib.request import Request, urlopen

class LinkParser(HTMLParser):
    def __init__(self, base):
        super().__init__()
        self.base, self.links = base, []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                full = urljoin(self.base, value)
                if full.startswith(("http://", "https://")) and full not in self.links:
                    self.links.append(full)

url = input("Enter page URL (Enter = https://www.python.org): ") or "https://www.python.org"
try:
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    html = urlopen(request, timeout=10).read().decode("utf-8", errors="replace")
    parser = LinkParser(url)
    parser.feed(html)
    with open("urls.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(parser.links))
    print(len(parser.links), "URLs saved to urls.txt")
except (OSError, ValueError) as e:
    print("Could not open the page:", e)
