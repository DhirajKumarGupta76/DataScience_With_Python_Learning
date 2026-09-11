# joke_generator.py

import random  # Import the random module

# List of jokes
jokes = [
    "Why don't programmers like nature? It has too many bugs.",
    "Why did the Python developer wear glasses? Because they couldn't C.",
    "Why was the computer cold? It left its Windows open.",
    "Why do Java developers wear glasses? Because they don't C#.",
    "Why did the programmer quit his job? Because he didn't get arrays."
]

# Select a random joke
joke = random.choice(jokes)

# Print the joke
print("😂 Random Joke:")
print(joke)