

import re

def analyze_header(header):
    findings = []

    # Check for spoofed sender
    if "spoof" in header.lower():
        findings.append("Possible spoofing detected")

    # Check for suspicious IP
    ips = re.findall(r"\d+\.\d+\.\d+\.\d+", header)
    if ips:
        findings.append(f"IPs found in header: {ips}")

    # Check for failed SPF/DKIM
    if "fail" in header.lower():
        findings.append("SPF/DKIM validation failed")

    return findings


if __name__ == "__main__":
    print("Paste Email Header:\n")
    header = input()

    results = analyze_header(header)

    print("\n🔍 Header Analysis:")
    if results:
        for r in results:
            print(f"⚠️ {r}")
    else:
        print("✅ No obvious phishing indicators")