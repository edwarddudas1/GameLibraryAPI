from storage import save_games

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
