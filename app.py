import requests


def fetch_joke():
    
    url = "https://official-joke-api.appspot.com/random_joke"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            setup = data["setup"]
            punchline = data["punchline"]

            print("\n😂 Here's your random joke:\n")
            print(setup)
            print(punchline)

        else:
            print("❌ Failed to fetch data. Status Code:", response.status_code)

    except requests.exceptions.RequestException as e:
        print("❌ Error occurred:", e)


if __name__ == "__main__":
    fetch_joke()
