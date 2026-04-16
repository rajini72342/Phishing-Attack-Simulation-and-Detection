

from sklearn.ensemble import RandomForestClassifier

# Example dataset (very basic)
X = [
    [1, 1, 1],  # phishing
    [0, 0, 0],  # legit
    [1, 0, 1],
    [0, 1, 0]
]

y = [1, 0, 1, 0]  # 1 = phishing, 0 = legit

model = RandomForestClassifier()
model.fit(X, y)

def predict(features):
    return model.predict([features])[0]


if __name__ == "__main__":
    print("Enter features (https, long_url, suspicious_symbols) as 0 or 1:")
    f1 = int(input("HTTPS (0/1): "))
    f2 = int(input("Long URL (0/1): "))
    f3 = int(input("Suspicious Symbols (0/1): "))

    result = predict([f1, f2, f3])

    if result == 1:
        print("⚠️ Phishing Detected")
    else:
        print("✅ Legitimate")