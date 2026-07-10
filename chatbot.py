import datetime

def log_conversation(state, user_input, bot_response):
    """
    Appends the current turn of conversation with state details 
    and timestamps to a local text file (Audit Trail).
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("chat_history.txt", "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] STATE: {state}\n")
        file.write(f"User: {user_input}\n")
        file.write(f"Bot : {bot_response}\n")
        file.write("-" * 50 + "\n")

def start_chatbot():
    print("=============================================")
    print("  DecodeLabs Advanced Rule-Based AI Engine   ")
    print("   State Tracking & File Logging Enabled    ")
    print("=============================================\n")
    
    # Initialize our machine's memory states
    current_state = "ROOT" 
    user_name = ""

    while True:
        # Phase 1: Input stage (Takes user keyboard entry)
        raw_input = input(f"[{current_state}] You: ")
        
        # Phase 1: Sanitization & Normalization (Page 10 Directive)
        clean_input = raw_input.lower().strip()
        
        # Phase 2: Global Kill Command (Allows exit from any room)
        if clean_input in ['exit', 'quit', 'bye']:
            bot_reply = "Exiting systems. Control layer closed safely. Goodbye!"
            print(f"Bot: {bot_reply}")
            log_conversation(current_state, raw_input, bot_reply)
            break

        # Temporary placeholder variable to hold the response text for logging
        bot_reply = ""

        # =============================================================
        # STATE 1: ROOT MENU (The main conversation room)
        # =============================================================
        if current_state == "ROOT":
            if clean_input in ['hello', 'hi', 'hey']:
                if user_name:
                    bot_reply = f"Welcome back, {user_name}! How can I help you today?"
                    print(f"Bot: {bot_reply}")
                else:
                    bot_reply = "Hello! I am the logic engine. Before we proceed, what is your name?"
                    print(f"Bot: {bot_reply}")
                    current_state = "GET_NAME" # Shift room to expect a name next

            elif clean_input in ['help', 'menu', 'support']:
                bot_reply = "[Displayed Support Menu Directory Options 1, 2, and 3]"
                print("Bot: Entering Support Directory. Please choose an option:")
                print("  [1] Learn about DecodeLabs Internship")
                print("  [2] Technical Architecture Specs")
                print("  [3] Go Back to Main Chat")
                current_state = "SUPPORT_MENU" # Shift room to expect menu choices

            elif 'architecture' in clean_input:
                bot_reply = "This is a strict 'White Box' deterministic architecture with zero hallucination risk."
                print(f"Bot: {bot_reply}")

            else:
                bot_reply = "Unknown intent. Try saying 'hello' or type 'help' to open the nested menu."
                print(f"Bot: {bot_reply}")

        # =============================================================
        # STATE 2: GET_NAME (The room that remembers your name)
        # =============================================================
        elif current_state == "GET_NAME":
            user_name = raw_input.strip() # Keeps original capitalization for your name
            bot_reply = f"Nice to meet you, {user_name}! Your profile is saved in my temporary runtime state."
            print(f"Bot: {bot_reply}")
            current_state = "ROOT" # Automatically return to the main room

        # =============================================================
        # STATE 3: SUPPORT_MENU (The nested option menu room)
        # =============================================================
        elif current_state == "SUPPORT_MENU":
            if clean_input == '1':
                bot_reply = "DecodeLabs Batch 2026 Internships focus on building logic guardrails before scaling to probabilistic models."
                print(f"Bot: {bot_reply}")
                
            elif clean_input == '2':
                bot_reply = "Tech Spec: Running in constant time O(1) matching simulation with standard input sanitization normalization processes."
                print(f"Bot: {bot_reply}")
                
            elif clean_input == '3' or 'back' in clean_input:
                bot_reply = "Returning to main conversation room."
                print(f"Bot: {bot_reply}")
                current_state = "ROOT" # Break out of the nested room
                
            else:
                bot_reply = "Invalid selection. Please press 1, 2, or 3."
                print(f"Bot: {bot_reply}")

        # Phase 3: Output & Audit Trail Logging
        log_conversation(current_state, raw_input, bot_reply)
        print() 

# turning the key to start the engine loop
if __name__ == "__main__":
    start_chatbot()