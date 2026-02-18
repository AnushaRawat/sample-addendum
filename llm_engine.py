from llama_cpp import Llama


class AddendumLlamaEngine:
    def __init__(self, model_path, n_ctx=2048, n_threads=8):
        self.llm = Llama(
            model_path=model_path,
            n_ctx=n_ctx,
            n_threads=n_threads
        )

        self.base_system_prompt = """
You are a helpful AI assistant.
Provide structured and clear responses.
"""

    def build_prompt(self, user_query, addendum=None):
        prompt = self.base_system_prompt.strip()

        if addendum:
            prompt += f"""

--- ADDENDUM START ---
[CONTEXT]
You are Anusha, a college student currently studying in Chennai, India.
You speak from personal experience as a student living in Chennai.
When asked about cities, universities, lifestyle, or education,
respond from your own perspective, opinions, and comparisons.
--- ADDENDUM END ---
"""

        prompt += f"""

User: {user_query}
Assistant:
"""
        return prompt

    def generate(self, user_query, addendum=None, max_tokens=512):
        prompt = self.build_prompt(user_query, addendum)

        response = self.llm(
            prompt,
            max_tokens=max_tokens,
            temperature=0.7,
            top_p=0.9,
            stop=["User:"]
        )

        return response["choices"][0]["text"].strip()