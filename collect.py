import requests
import os
from dotenv import load_dotenv
import json
from rich import print as rprint

load_dotenv('./.env')

API_KEY = os.getenv('API_KEY')

def load_content():
    response = requests.get(f'https://newsapi.org/v2/everything?q=iran+OR+hezbollah+OR+hamas&apiKey={API_KEY}').json()
    return response

if __name__ == '__main__':
    rprint(load_content()['articles'][0])