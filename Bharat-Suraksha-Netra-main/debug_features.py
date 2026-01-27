
import logging
import re
import whois
import socket
import ssl
from urllib.parse import urlparse
from datetime import datetime
import numpy as np

# Mocking the AdvancedURLFeatureExtractor class for testing
class AdvancedURLFeatureExtractor:
    @staticmethod
    def get_domain_age(url):
        try:
            domain = urlparse(url).netloc
            print(f"DEBUG: Extracting WHOIS for domain: {domain}")
            domain_info = whois.whois(domain)
            print(f"DEBUG: Domain Info: {domain_info}")
            creation_date = domain_info.creation_date
            if isinstance(creation_date, list):
                creation_date = creation_date[0]
            if creation_date:
                age = (datetime.now() - creation_date).days
                print(f"DEBUG: Domain Age: {age}")
                return age
        except Exception as e:
            print(f"DEBUG: Domain age extraction error: {e}")
        return 0

    @staticmethod
    def check_ssl_certificate(url):
        domain = urlparse(url).netloc
        try:
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=3) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as secure_sock:
                    _ = secure_sock.getpeercert()
                    print(f"DEBUG: SSL Check Passed")
                    return 1
        except Exception as e:
            print(f"DEBUG: SSL Check Failed: {e}")
            return 0

    @staticmethod
    def calculate_entropy(text):
        prob = [float(text.count(c)) / len(text) for c in set(text)]
        return -sum(p * np.log2(p) for p in prob)

    @staticmethod
    def count_suspicious_words(url):
        suspicious_words = ['login', 'verify', 'account', 'secure', 'webscr', 'banking']
        return sum(word in url.lower() for word in suspicious_words)

    @staticmethod
    def extract_advanced_features(url):
        features = {}
        parsed_url = urlparse(url)
        features['url_length'] = len(url)
        features['domain_length'] = len(parsed_url.netloc)
        features['path_length'] = len(parsed_url.path)
        features['num_digits'] = sum(c.isdigit() for c in url)
        features['num_special_chars'] = sum(not c.isalnum() and not c.isspace() for c in url)
        features['has_ip'] = int(bool(re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', url)))
        features['num_subdomains'] = max(0, len(parsed_url.netloc.split('.')) - 2)
        features['has_suspicious_tld'] = int(parsed_url.netloc.split('.')[-1] in ['tk', 'ml', 'ga', 'cf', 'cn'])
        features['domain_age'] = AdvancedURLFeatureExtractor.get_domain_age(url)
        features['has_ssl'] = AdvancedURLFeatureExtractor.check_ssl_certificate(url)
        features['entropy'] = AdvancedURLFeatureExtractor.calculate_entropy(url)
        features['suspicious_words'] = AdvancedURLFeatureExtractor.count_suspicious_words(url)
        return features

# Test with Canva
url = "https://www.canva.com/design/DAF5/view"
print(f"Testing URL: {url}")
features = AdvancedURLFeatureExtractor.extract_advanced_features(url)
print("\nExtracted Features:")
for k, v in features.items():
    print(f"{k}: {v}")
