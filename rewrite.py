from transformers import pipeline

# Load IBM Granite model from Hugging Face
generator = pipeline("text-generation", model="ibm/granite-13b-instruct")

def rewrite_text(text, tone):
    prompt = f"Rewrite the following text in a {tone} tone while preserving its meaning:\n{text}"
    result = generator(prompt, max_new_tokens=300)[0]['generated_text']
    return result.strip()
