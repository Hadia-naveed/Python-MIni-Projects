import json
import difflib

with open("Questions.json", 'r') as file:
    responses = json.load(file)

def get_response(user_input):
    user_input = user_input.lower()
    
    for key in responses:
        if key in user_input:
            return responses[key]
    # If no exact match, try fuzzy matching
    possible_matches = difflib.get_close_matches(user_input, responses.keys(), n=1, cutoff=0.5)
    
    if possible_matches:
        best_match = possible_matches[0]
        return responses[best_match]
    
    return "Sorry, I don't understand that. Can you rephrase?"

def chat():
    # Welcome message (runs only once)
    print("\n__BIBO Chatbot__ 🤖")
    print("How can I help you? (type 'exit' to quit)\n")

    # Main loop
    while True:
        user_input = input("You: ")
        
        if "exit" in user_input.lower():
            print("BIBO: Have a nice day. Bye! 👋")
            break
        
        response = get_response(user_input)
        print("BIBO:", response)

if __name__ == "__main__":
    chat()
