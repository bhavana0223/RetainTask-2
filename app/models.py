from datetime import datetime

class URLMapping:
    def __init__(self, original_url, short_code):
        self.original_url = original_url
        self.short_code = short_code
        self.created_at = datetime.utcnow()
        self.clicks = 0
