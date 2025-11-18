# src/feature_extraction.py
import re
import math
from collections import Counter
from urllib.parse import urlparse

SUSPICIOUS_WORDS = ['login', 'secure', 'account', 'update', 'verify', 'bank', 'confirm', 'signin', 'paypal', 'ebay']

def has_ip(url):
    return 1 if re.search(r'(\d{1,3}\.){3}\d{1,3}', url) else 0

def url_length(url):
    return len(url)

def count_dots(url):
    return url.count('.')

def has_at_symbol(url):
    return 1 if '@' in url else 0

def has_https(url):
    return 1 if url.lower().startswith('https') else 0

def has_dash_in_domain(url):
    try:
        return 1 if '-' in urlparse(url).netloc else 0
    except:
        return 0

def count_subdirs(url):
    try:
        return urlparse(url).path.count('/')
    except:
        return 0

def suspicious_words_count(url):
    s = url.lower()
    return sum(s.count(w) for w in SUSPICIOUS_WORDS)

def entropy(s):
    if not s:
        return 0
    probs = [c/len(s) for _, c in Counter(s).items()]
    return -sum(p * math.log(p, 2) for p in probs)

def domain_entropy(url):
    try:
        domain = urlparse(url).netloc.split(':')[0]
        return entropy(domain)
    except:
        return 0

def extract_features(url):
    return {
        'has_ip': has_ip(url),
        'url_length': url_length(url),
        'num_dots': count_dots(url),
        'has_at': has_at_symbol(url),

        # FIX THIS NAME
        'contains_https': has_https(url),

        'has_dash_domain': has_dash_in_domain(url),
        'count_subdirs': count_subdirs(url),
        'suspicious_word_count': suspicious_words_count(url),
        'domain_entropy': domain_entropy(url)
    }


