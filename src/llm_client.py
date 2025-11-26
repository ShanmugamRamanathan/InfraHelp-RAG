import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# Load HF API key
load_dotenv()
HF_API_KEY = os.getenv("HF_API_KEY")

MODEL_NAME = "mistralai/Mistral-7B-Instruct-v0.2"

# Initialize client
client = InferenceClient(
    model=MODEL_NAME,
    token=HF_API_KEY
)

def build_prompt(context, question):
    prompt = f"""
You are an IT monitoring and SCCM/SCOM expert.

Use ONLY the context below to answer the user's question.
If the answer is not in the context, respond with:
"I don't know based on the provided context."

---------------------
CONTEXT:
{context}
---------------------

QUESTION:
{question}

Provide a short, accurate answer in simple English.
"""
    return prompt

def generate_answer(context_chunks, question):
    merged_context = "\n\n".join(context_chunks)
    prompt = build_prompt(merged_context, question)

    # Use the HF chat API (correct endpoint)
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        max_tokens=250,
        temperature=0.2
    )

    return response.choices[0].message["content"]

if __name__ == "__main__":
    test_context = [
        "SCOM Heartbeat Failure occurs if the agent is overloaded or the network drops.",
        "Restarting the HealthService fixes temporary heartbeat issues."
    ]

    test_question = "How do I fix SCOM heartbeat failure?"

    print("▶ Testing LLM client...\n")
    answer = generate_answer(test_context, test_question)
    print("LLM Answer:\n", answer)