import ollama

# Send a question to our local language model
response = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[
        {
            "role": "user",
            "content": "Explain what TF-IDF is in two sentences."
        }
    ]
)

# Display the model's answer
print(response["message"]["content"])
