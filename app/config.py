import os


def load_env():
    try:
        from dotenv import load_dotenv
    except ModuleNotFoundError:
        return

    load_dotenv()


def get_openai_api_key():
    load_env()
    return os.getenv("OPENAI_API_KEY")

