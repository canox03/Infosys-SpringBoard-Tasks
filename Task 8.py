import string
import random

class URLShortener:
    def __init__(self):
        self.url_to_code = {}   # long_url -> short_code
        self.code_to_url = {}   # short_code -> long_url
        self.base_url = "http://short.ly/"
        self.code_length = 6

    def _generate_code(self):
        chars = string.ascii_letters + string.digits
        return ''.join(random.choice(chars) for _ in range(self.code_length))

    def shorten(self, long_url):
        # Handle duplicate URLs
        if long_url in self.url_to_code:
            return self.base_url + self.url_to_code[long_url]

        # Generate unique short code
        while True:
            code = self._generate_code()
            if code not in self.code_to_url:
                break

        self.url_to_code[long_url] = code
        self.code_to_url[code] = long_url

        return self.base_url + code

    def expand(self, short_url):
        code = short_url.replace(self.base_url, "")
        return self.code_to_url.get(code, "URL not found")


# ------------------- Example Usage -------------------

shortener = URLShortener()

short_url = shortener.shorten("https://example.com/page/123")
print("Short URL:", short_url)

original = shortener.expand(short_url)
print("Original URL:", original)

# Duplicate URL test
same_short = shortener.shorten("https://example.com/page/123")
print("Same URL gives same short code:", same_short)
