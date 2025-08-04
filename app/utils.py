import re
import random
import string

def is_valid_url(url):
    pattern = re.compile(
        r'^(https?://)?'  # http:// or https://
        r'([\da-z\.-]+)\.([a-z\.]{2,6})'  # domain name
        r'([/\w \.-]*)*/?$'  # resource path
    )
    return re.match(pattern, url)

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
