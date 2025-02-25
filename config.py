import os
from dotenv import load_dotenv

load_dotenv()

def load_prompt(file_name):
    dir_path = os.path.dirname(os.path.realpath(__file__))
    prompt_path = os.path.join(dir_path, 'prompts', f'{file_name}.txt')

    try:
        with open(prompt_path, 'r', encoding='utf-8') as file:
            return file.read().strip()
    except FileNotFoundError:
        print(f"Could not find file: {prompt_path}")
        raise

PORT = int(os.getenv('PORT', 80))

SYSTEM_MESSAGE = load_prompt('system_prompt')
VOICE = 'Coral'