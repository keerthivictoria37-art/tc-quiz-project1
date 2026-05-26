from groq import Groq

client = Groq(api_key="YOUR_API_KEY")

def generate_question(topic):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """You are a quiz master. Format EXACTLY like:
QUESTION: ...
A) ... B) ... C) ... D) ...
ANSWER: (letter only)
EXPLANATION: (one sentence)"""
            },
            {"role": "user", "content": f"Generate a quiz question about: {topic}"}
        ]
    )
    return response.choices[0].message.content

def parse_question(raw):
    lines = raw.strip().split("\n")
    question, options, answer, explanation = "", [], "", ""

    for line in lines:
        if line.startswith("QUESTION:"):
            question = line.replace("QUESTION:", "").strip()
        elif line.startswith(("A)", "B)", "C)", "D)")):
            options.append(line.strip())
        elif line.startswith("ANSWER:"):
            answer = line.replace("ANSWER:", "").strip()
        elif line.startswith("EXPLANATION:"):
            explanation = line.replace("EXPLANATION:", "").strip()

    return question, options, answer, explanation

def run_quiz():
    print("Welcome to AI Quiz Bot!")
    topic = input("Enter a topic: ")
    score = 0

    for i in range(3):
        raw = generate_question(topic)
        question, options, answer, explanation = parse_question(raw)

        print(f"\nQ{i+1}: {question}")

        for opt in options:
            print(f"  {opt}")

        user_answer = input("Your answer (A/B/C/D): ").strip().upper()

        if user_answer == answer:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Answer was {answer}")

        print(f"Explanation: {explanation}")

    print(f"\nFinal Score: {score}/3")

run_quiz()
