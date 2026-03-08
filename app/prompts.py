def build_prompt(user_question: str):

    prompt = f"""
You are a helpful AI assistant.

Answer the user question clearly and concisely.

Question:
{user_question}

Answer:
"""

    return prompt