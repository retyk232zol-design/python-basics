import random

def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"Вызвана функция {func.__name__} с аргументами ({args}, {kwargs})")
        return func(*args, **kwargs)
    return wrapper

def ask_number(prompt, low, high):
    while True:
        try:
            n = int(input(prompt))
            if low <= n <= high:
                return n
            print(f"Введи число от {low} до {high}")
        except ValueError:
            print("Это не число")

@log_call
def play(low=1, high=50):
    secret = random.randint(low, high)
    tries = 0
    while True:
        guess = ask_number(f"Твоё число (от {low} до {high}): ", low, high)
        tries += 1
        if guess < secret:
            print("Больше")
        elif guess > secret:
            print("Меньше")
        else:
            return tries

print(f"Угадал за {play()} попыток")
