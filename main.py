import os
from dotenv import load_dotenv
from google import genai

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    while True:
        query = input("What do you want to ask? ")
        if query == "quit":
            break
        else:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=query
            )

            if response is not None:
                print(response.text)
            else:
                print("Sorry, I can't understand.")

if __name__ == "__main__":
    main()
