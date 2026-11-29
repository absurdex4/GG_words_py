import random as rd 
from num2words import num2words
from word2number import w2n

def parse_guess(text):
    cleaned = text.strip().lower()
    try:
        n = w2n.word_to_num(cleaned)
    except ValueError:
        return None

    if not (1 <=n <= 100):
        return None

    if n > 20 and n % 10 != 0 and "-" not in cleaned:
        return None

    return n 

def main():
    secret = rd.randint(1, 100)
    attempts = 0

    print("Guess a number!")
    print("Please input your guess. Write it like this: 'sixty-seven'.")

    while True:
        raw = input("Your guess: ")
        guess = parse_guess(raw)

        if guess is None:
            print("Please write a number 1-100 in English.")
            continue 
        attempts +=1

        if guess < secret:
            print("Too small! Try higher!")
        elif guess > secret:
            print("Too big! Try lower!")
        else:
            print(f"Correct! The secret number was {num2words(secret)}. Attempts: {attempts}.")
            break 

if __name__=="__main__":
    main()
