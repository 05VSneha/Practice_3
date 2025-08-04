def number_guessing_game():
    print("🎯 Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    
    # Random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0

