from app.config import get_openai_api_key


def generate_text(prompt, temperature=0.3):
    api_key = get_openai_api_key()

    if not api_key:
        return {
            "text": demo_response(prompt),
            "model": "demo-mode",
            "used_llm": False,
        }

    from openai import OpenAI

    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=temperature,
    )

    return {
        "text": response.choices[0].message.content,
        "model": "gpt-4o-mini",
        "used_llm": True,
    }


def demo_response(prompt):
    return (
        "Demo mode response. Add OPENAI_API_KEY in your .env file to call a real LLM. "
        f"Prompt received: {prompt[:120]}"
    )

