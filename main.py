from games import add_game, show_games, find_game, remove_game
from storage import load_games
  
list_of_games = load_games()
  
while True:
    print("1. Add game")
    print("2. Show games")
    print("3. Find game")
    print("4. Remove game")
    print("5. Exit")

    num = int(input("Choose: "))

    if num < 1 or num > 5:
        print("Wrong!!")
    elif num == 1:
        add_game(list_of_games)
    elif num == 2:
        show_games(list_of_games)
    elif num == 3:
        find_game(list_of_games)
    elif num == 4:
        remove_game(list_of_games)
    elif num == 5:
        break
        
    