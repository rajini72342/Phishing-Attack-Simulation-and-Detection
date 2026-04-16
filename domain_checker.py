
import socket

def check_domain(domain):
    result = {}

    try:
        ip = socket.gethostbyname(domain)
        result['resolved_ip'] = ip
        result['valid_domain'] = True
    except:
        result['valid_domain'] = False

    # Suspicious TLDs
    suspicious_tlds = ['.xyz', '.tk', '.ml', '.ga', '.cf']
    result['suspicious_tld'] = any(domain.endswith(tld) for tld in suspicious_tlds)

    return result


if __name__ == "__main__":
    domain = input("Enter domain: ")

    analysis = check_domain(domain)

    print("\n🔍 Domain Analysis:")
    for key, value in analysis.items():
        print(f"{key}: {value}")

    if analysis['valid_domain'] and not analysis['suspicious_tld']:
        print("\n✅ Likely Safe Domain")
    else:
        print("\n⚠️ Suspicious Domain")