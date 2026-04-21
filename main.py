import json

# Load knowledge base
with open("knowledge_base.json") as f:
    data = json.load(f)

# Lead capture function
def mock_lead_capture(name, email, platform):
    print(f"Lead captured successfully: {name}, {email}, {platform}")

# Intent detection
def detect_intent(user_input):
    text = user_input.lower()

    if "hi" in text or "hello" in text:
        return "greeting"
    elif "price" in text or "plan" in text:
        return "pricing"
    elif "buy" in text or "subscribe" in text or "want" in text:
        return "high_intent"
    else:
        return "other"

print("AI Agent started... Type 'exit' to stop")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    intent = detect_intent(user_input)

    if intent == "greeting":
        print("Agent: Hello! How can I help you?")

    elif intent == "pricing":
        basic = data["basic_plan"]
        pro = data["pro_plan"]

        print(f"Agent: Basic plan is {basic['price']} with {basic['videos']}.")
        print(f"Agent: Pro plan is {pro['price']} with {pro['videos']} and {pro['resolution']}.")

    elif intent == "high_intent":
        print("Agent: Awesome! You're interested in AutoStream 🚀")

        name = input("Agent: What's your name? ")
        email = input("Agent: Your email? ")
        platform = input("Agent: Which platform do you use (YouTube/Instagram)? ")

        print("Agent: Thanks! Capturing your details...")

        mock_lead_capture(name, email, platform)

    else:
        print("Agent: Sorry, I didn't understand. Please ask about pricing or plans.")