from fastapi import FastAPI
import json
import os




def load_games():
    with open("games.json", "r") as file:
        games = json.load(file)
    return games               
  
def save_games(games):
    with open("games.json", "w") as file:
        json.dump(games, file, indent=4)
    
def add_game(games):
    title = input("Type the name of game: ")
    genre = input("Type the genre of game: ")
    
    title = title.strip()
    genre = genre.strip()
        
    
    if not title.strip() or not genre.strip():
        print("Title and genre cannot be empty")
        return

    while True:
        try:
            rating = int(input("Type the rating of game: "))
        except ValueError:
            print("You must enter a number!")
            continue

        if rating < 1 or rating > 10:
            print("Rating must be between 1 and 10")
        else:
            break
        
    game = {
        "title": title,
        "genre": genre,
        "rating": rating
    }
    
    games.append(game)
    save_games(games)
            
    
    
    
def show_games(games):
    if not games:
        print("Your library is empty")
        return
    
    print("Your games: \n")
    for i,game in enumerate(games, start=1):
        print(f"{i}. {game["title"]} | {game["genre"]} | {game["rating"]}")
    
    
        
    
def find_game(game):
    name = input("Type the game that u wanna find: ")
    name = name.strip()
    
    found = False
    for i in game:
        if i["title"] == name:
            found = True
            
    if found == False:
        print(f"No, the '{name}' is not here")
    else:
        print(f"Yes, the '{name}' is here")
        
def remove_game(games):
    name = input("Type the game that u wanna delete from the list: ")
    found = False
    for i in games:
        if i["title"] == name:
            found = True
            break
        else:
            found   
            
    if found == False:
        print("There is no game in the list with this name, or something wrong")
    else:
        games.remove(i)
        save_games(games)
        print(f"The {name} is succsesfull deleted from the list")


list_of_games = load_games()
# print("Loaded:", type(list_of_games), list_of_games)
# print(type(list_of_games))
# print(list_of_games)
  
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
        
    