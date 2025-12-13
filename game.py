import random

def generate_number():
    digits = list("0123456789")
    random.shuffle(digits)
    return "".join(digits[:4])

def count_bulls_and_cows(secret, guess):
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(g in secret for g in guess) - bulls
    return bulls, cows

def main():
    print("Добро пожаловать в игру 'Быки и Коровы'!")
    
    secret = generate_number()

    attempts = 0
    while True:
        guess = input("Введите 4-значное число: ")
        
        if not (guess.isdigit() and len(guess) == 4):
            print("Ошибка: введите именно 4 цифры.")
            continue
        
        attempts += 1
        bulls, cows = count_bulls_and_cows(secret, guess)

        print(f"Быки: {bulls}, Коровы: {cows}")

        if bulls == 4:
            print(f"Поздравляем! Вы угадали число {secret} за {attempts} попыток.")
            break

if __name__ == "__main__":
    main()
