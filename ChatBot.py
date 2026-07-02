from datetime import datetime

print("=" * 55)
print("           RULE-BASED CHATBOT")
print("=" * 55)
print("Type 'help' to see commands")
print("Type 'bye' to exit")

chat_history = []

while True:

    user_input = input("\nYou: ").lower().strip()

    chat_history.append("You: " + user_input)

    if user_input == "bye":
        response = "Goodbye! Have a nice day."

    elif user_input == "history":

        print("\n------ CHAT HISTORY ------")

        for message in chat_history:
            print(message)

        print("--------------------------")
        continue

    elif user_input == "help":
        response = """
Available Commands:
- hi
- hello
- how are you
- what is ai
- tell me about python
- date
- time
- favorite color
- happy / sad / angry
- history
- bye
"""

    elif user_input in ["hi", "hello", "hey", "hii"]:
        response = "Hello! How can I help you today?"

    elif "your name" in user_input:
        response = "I am RuleBot, a simple rule-based chatbot."

    elif "how are you" in user_input:
        response = "I am doing well. Thanks for asking."

    elif "ai" in user_input:
        response = "AI stands for Artificial Intelligence."

    elif "python" in user_input:
        response = "Python is a popular programming language used in AI, Data Science, and Web Development."
    
    elif "time" in user_input:
        current_time = datetime.now().strftime("%H:%M:%S")
        response = "Current time is " + current_time

    elif "date" in user_input:
        current_date = datetime.now().strftime("%d-%m-%Y")
        response = "Today's date is " + current_date

    elif "favorite color" in user_input:
        response = "I don't have personal preferences, but blue is a popular color."

    elif any(word in user_input for word in ["happy", "great", "awesome", "excited"]):
        response = "That's great to hear! Keep smiling."

    elif any(word in user_input for word in ["sad", "upset", "unhappy"]):
        response = "I'm sorry you're feeling that way. I hope things get better soon."

    elif any(word in user_input for word in ["angry", "mad", "frustrated"]):
        response = "Try taking a short break and stay calm. Things often become easier afterward."

    elif "thank" in user_input:
        response = "You're welcome."

    else:
        response = "Sorry, I don't understand that question."

    print("Bot:", response)

    chat_history.append("Bot: " + response)

    if user_input == "bye":
        break