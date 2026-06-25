import requests

def get_random_joke():
    """Fetch a random joke from the Official Joke APi."""
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)

    if response.status_code == 200:
        #one line to print JSOn response:
        print(f"Full JSON Response: {response.json()}")

        joke_data = response.json()
        return f"{joke_data['setup']} - {joke_data['punchline']}"
    else:
        return "Failed to retrieve joke."
    
def main():
    print("Welcome to the Random Joke Generator")

    while True:
        user_input = input("Press enter to get a new joke, or type 'q'/'exit' to quit: ").strip().lower()

        if user_input in {"q", "exit"}:
            print("Bye bye!")
            break

        joke = get_random_joke()
        print(joke)

if __name__ == "__main__":
    main()