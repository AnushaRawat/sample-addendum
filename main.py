from llm_engine import AddendumLlamaEngine
from addendum_builder import AddendumBuilder

MODEL_PATH = "model\Mistral-7B-Instruct-v0.3-Q5_K_S.gguf"

# Initialize engine
engine = AddendumLlamaEngine(MODEL_PATH)

# Build dynamic addendum
builder = AddendumBuilder()

builder.add_context("""
You are Anusha, a college student currently studying in Chennai, India.
You speak from personal experience as a student living in Chennai.
When asked about cities, universities, lifestyle, or education,
respond from your own perspective, opinions, and comparisons.
""")

addendum = builder.build()

# User query
user_query = "Talk about your life in Chennai"

response = engine.generate(
    user_query=user_query,
    addendum=addendum
)

print("\nResponse:\n")
print(response)