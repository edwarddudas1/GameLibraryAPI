from fastapi import FastAPI



list_of_games = []

def add_game(games):
    title = input("Type the name of game: ")
    genre = input("Type the genre of game: ")
    rating = int(input("Type the rating of game: "))
    game = {
            "title": title,
            "genre": genre,
            "rating": rating
    }
    
    if not title.strip() or not genre.strip():
        print("Title and genre cannot be empty")
    else:
        games.append(game)
        
    
    
    
def show_games(games):
    print("Your games: \n")
    for i,game in enumerate(games, start=1):
        print(f"{i}. {game["title"]} | {game["genre"]} | {game["rating"]}")
    
    if not games:
        print("Your library is empty")
        return
        
    
def find_game(game):
    name = input("Type the game that u wanna find: ")
    name = name.strip()
    
    found = False
    for i in game:
        if i["title"] == name:
            found = True
        else:
            found
            
    if found == False:
        print(f"No, the '{name}' is not here")
    else:
        print(f"Yes, the '{name}' is here")
        
def remove_game(game):
    name = input("Type the game that u wanna delete from the list: ")
    found = False
    for i in game:
        if i["title"] == name:
            found = True
            break
        else:
            found   
            
    if found == False:
        print("There is no game in the list with this name, or something wrong")
    else:
        game.remove(i)
        print(f"The {name} is succsesfull deleted from the list")
        
  
  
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
        
    