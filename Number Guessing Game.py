secret = 27
attempts = 5
print("Welcome to the number guessing Game!")
print("I am thinking of a number between 1 and 50. can you guess it?")
while attempts>0:
    print(f"\nYou have {attempts}attempts left.")
    guess = int(input("Enter your guess :"))
    if guess == secret:
        print(f"Congratulations!you guessed my numer!")
        break
    else:
        attempts -= 1
        difference= abs(secret-guess)
        if difference <= 3:
            hint = "hot!"
        elif difference <=7:
            hint="warm!"
        elif difference <= 15:
            hint = "cold!"
        else:
            hint = "ice cold"
            print(f"Wrong guess! your hint: you are {hint}.")
            if attempts >0 :
                print("remaining lives:" , end ="")
                for _ in range(attempts):
                    print("❤️",end = "")
print()
if attempts == 0:
    print("Game over you have run out of lives!")
    print("the secret number was: {secret}")