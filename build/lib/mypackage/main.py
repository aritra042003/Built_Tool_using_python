import requests

def main():
    print("🚀 My Setuptools Project Running!")
    response = requests.get("https://api.github.com")
    print(f"Status Code: {response.status_code}")

if __name__ == "__main__":
    main()
