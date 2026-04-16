

import re
import requests
from urllib.parse import urlparse

def check_url(url):
    result = {}

    # 1. Check HTTPS
    result['https'] = url.startswith("https")

    # 2. Check IP in URL
    result['ip_in_url'] = bool(re.match(r"^http[s]?://\d+\.\d+\.\d+\.\d+", url))

    # 3. URL Length
    result['long_url'] = len(url) > 75

    # 4. Suspicious symbols (@, -)
    result['suspicious_symbols'] = "@" in url or "-" in url

    # 5. Domain age (basic check)
    try:
        response = requests.get(url, timeout=5)
        result['reachable'] = response.status_code == 200
    except:
        result['reachable'] = False

    return result


if __name__ == "__main__":
    url = input("Enter URL: ")
    analysis = check_url(url)

    print("\n🔍 URL Analysis:")
    for key, value in analysis.items():
        print(f"{key}: {value}")

    if sum(analysis.values()) < 3:
        print("\n✅ Likely Legitimate")
    else:
        print("\n⚠️ Potential Phishing URL")