from openai import OpenAI

client = OpenAI(
  base_url = "https://integrate.api.nvidia.com/v1",
  api_key = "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"

)
while True:
    question = input("You: ")

    if question.lower() == "exit":
        break

    completion = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b",
        messages=[{"role": "user", "content": question}],
        temperature=1,
        max_tokens=16384,
        stream=False
    )

    print("AI:", completion.choices[0].message.content)