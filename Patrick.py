import requests

url = "https://f-api.ir/api/facts/random?category=technology"

def get_random_technology_fact():
    response = requests.get(url)
    if response.status_code == 200:
        fact_data = response.json()
        fact_text = fact_data.get('text') or fact_data.get('fact') or str(fact_data)
        print(f"Did you know? {fact_text}")
    else:
        print("FAILED TO FETCH FACT")

while True:
    get_random_technology_fact()
    user_input = input("Press Enter to get another fact or type 'q' to quit: ")
    if user_input.lower() == 'q':
        break