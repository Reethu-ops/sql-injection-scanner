import requests

print("=" * 50)
print("SQL Injection Vulnerability Scanner")
print("=" * 50)

payloads = [
    "'",
    "\"",
    "' OR '1'='1",
    "\" OR \"1\"=\"1",
    "'--",
    "\"--"
]

url = input("Enter URL with parameter: ")

vulnerable = False

for payload in payloads:

    test_url = url + payload

    try:
        print(f"\nTesting: {test_url}")

        response = requests.get(test_url, timeout=15)

        errors = [
            "sql syntax",
            "mysql",
            "syntax error",
            "unclosed quotation mark",
            "sqlite",
            "oracle",
            "postgresql",
            "database error"
        ]

        for error in errors:
            if error.lower() in response.text.lower():
                print(f"[+] Possible SQL Injection Vulnerability Found!")
                print(f"[+] Payload Used: {payload}")
                vulnerable = True
                break

    except requests.exceptions.RequestException as e:
        print(f"Connection Error: {e}")
        continue

if not vulnerable:
    print("\n[-] No SQL Injection vulnerability detected.")

print("\nScan Completed.")