import ipaddress
from urllib.parse import urlparse

FEATURE_NAMES = [
    "url_length",
    "hostname_length",
    "path_length",
    "dot_count",
    "hyphen_count",
    "at_count",
    "question_count",
    "equal_count",
    "digit_count",
    "https_in_url",
    "has_ip",
    "subdomain_count",
    "suspicious_word_count",
    "uses_https"
]

SUSPICIOUS_WORDS = [
    "login", "verify", "account", "secure",
    "update", "banking", "signin", "password",
    "confirm", "wallet", "free", "support"
]


def extract_features(url):

    url = str(url).strip()

    parsed = urlparse(
        url if "://" in url else "http://" + url
    )

    hostname = parsed.hostname or ""
    path = parsed.path or ""

    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    subdomain_count = max(
        0, len(hostname.split(".")) - 2
    )

    suspicious_count = sum(
        word in url.lower()
        for word in SUSPICIOUS_WORDS
    )

    return [
        len(url),
        len(hostname),
        len(path),
        url.count("."),
        url.count("-"),
        url.count("@"),
        url.count("?"),
        url.count("="),
        sum(c.isdigit() for c in url),
        int("https" in url.lower()),
        has_ip,
        subdomain_count,
        suspicious_count,
        int(parsed.scheme.lower() == "https")
    ]
    