import os
import sys
from dotenv import load_dotenv

load_dotenv()

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.database.updater.scheduler import start_scheduler
from src.database.chatbot.query_engine import query_chatbot

import threading

def main():
    print("Starting Dynaminc Chatbot...")

    scheduler_thread = threading.Thread(target=start_scheduler, daemon=True)
    scheduler_thread.start()
    print("Chatbot is ready! Type 'quit' or 'exit' to stop.")
    print("-" * 50)

    while True:
        try:
            user_input = input("\nYou:")
            if user_input.lower() in ['exit', 'quit']:
                print("GoodBye!")
                break
            answer = query_chatbot(user_input)
            print(f"Bot: {answer}")
        except KeyboardInterrupt:
            print("\nGoodBye!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == __name__:
    main()