while True:
    game_difficulty = int(input("Уровень сложности игры: "))
    if game_difficulty <= 99:
        print("Легкий уровень")
    elif game_difficulty >= 100 and game_difficulty <= 499:
        print("Средний уровень")
    elif game_difficulty >= 500 and game_difficulty <= 999:
        print("Сложный уровень")
    elif game_difficulty >= 1000:
        print("Уровень эксперта")
TEST
test 2
