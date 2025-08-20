import numpy as np
def game_core_v3(number: int=1) -> int:
    """
    Args:
        number (int, optional): Загаданное число. Defaults to 1.

    Returns:
        int: Число попыток
    """
    # Ваш код начинается здесь
    # Алгоритм бинарного поиска
    count = 0
    random_number = np.random.randint(1,101)
    low_level = 1
    hight_level = 100
    while True: 
        if random_number > number and random_number != 2:
            count += 1
            hight_level = random_number
            random_number = (random_number + low_level) // 2
        elif random_number > number and random_number == 2:
            count += 1
            random_number = 1
        elif random_number < number and random_number != 99:
            count += 1
            low_level = random_number
            random_number = (random_number + hight_level) // 2
        elif random_number < number and random_number == 99:
            random_number = 100
            count += 1
        else:
            break

    # Ваш код заканчивается здесь

    return count

def score_game(random_predict) -> int:
    """За какое количество попыток в среднем за 10000 подходов угадывает наш алгоритм

    Args:
        random_predict ([type]): функция угадывания

    Returns:
        int: среднее количество попыток
    """
    count_ls = []
    #np.random.seed(1)  # фиксируем сид для воспроизводимости
    random_array = np.random.randint(1, 101, size=(10000))  # загадали список чисел

    for number in random_array:
        count_ls.append(game_core_v3(number))

    score = int(np.mean(count_ls))
    print(f"Ваш алгоритм угадывает число в среднем за: {score} попытки")
    
score_game(game_core_v3)
