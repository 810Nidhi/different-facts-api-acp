import requests
import time


def fetch_fact_from_url(url: str):
    """
    Fetches a random fact from a given URL and prints it.
    """
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers, timeout=5)

        if response.status_code == 200:
            data = response.json()

            # Handle different APIs safely
            if isinstance(data, dict) and "text" in data:
                print(f"\nDid you know? {data['text']}")

            elif isinstance(data, dict) and "fact" in data:
                print(f"\nDid you know? {data['fact']}")

            else:
                print("\nReceived unexpected data format.")

        else:
            print(f"\nFailed to retrieve fact. Status code: {response.status_code}")

    except Exception as e:
        print(f"\nAn error occurred: {e}")


def main():
    print("Welcome to the Random Fact Fetcher!")
    print("Choose a category to fetch a random fact:")

    categories = {
        "1": "General Fact",
        "2": "Technology Fact",
        "3": "History Fact",
        "4": "Science Fact",
        "5": "Sports Fact",
        "6": "Music Fact",
    }

    for key, category in categories.items():
        print(f"{key}. {category}")

    while True:
        category_choice = input("\nEnter the number corresponding to the category you want to explore (or 'q' to quit): ")

        if category_choice.lower() == 'q':
            print("Goodbye!")
            break

        # 🔧 Use working APIs (theme SAME, only backend fixed)
        if category_choice == "1":
            url = "https://uselessfacts.jsph.pl/random.json?language=en"

        elif category_choice == "2":
            url = "https://uselessfacts.jsph.pl/category/Technology.json?language=en"  

        elif category_choice == "3":
            url = "https://uselessfacts.jsph.pl/category/History.json?language=en"   

        elif category_choice == "4":
            url = "https://uselessfacts.jsph.pl/category/Science.json?language=en"   

        elif category_choice == "5":
            url = "https://uselessfacts.jsph.pl/category/Sports.json?language=en"   # sports fallback

        elif category_choice == "6":
            url = "https://uselessfacts.jsph.pl/category/Music.json?language=en"   # music fallback

        else:
            print("Invalid choice, please try again.")
            continue

        fetch_fact_from_url(url)

        # ✅ FIX: prevent API blocking
        time.sleep(2)

        continue_choice = input("\nDo you want to get another fact? (yes/no): ").strip().lower()

        if continue_choice not in ["yes", "y"]:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()