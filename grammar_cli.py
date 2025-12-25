# grammar_cli.py
from grammar_model import GrammarCorrector

def main():
    gc = GrammarCorrector()
    
    print("\n📖 Welcome to the Grammar Corrector CLI!")
    print("Type 'exit' to quit.\n")
    
    while True:
        user_input = input("Enter a sentence to correct: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye! 👋")
            break
        
        corrected = gc.correct(user_input)
        print(f"Corrected: {corrected}\n")

if __name__ == "__main__":
    main()
