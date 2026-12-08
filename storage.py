import json

def load_games():    
    try:
        with open("games.json", "r") as file:
            games = json.load(file)
            return games 
    except FileNotFoundError:
        print("File not found")
        return []
    except json.JSONDecodeError:
        print("File is destroyed or something wrong with him")
        return []
             
  
def save_games(games):
    with open("games.json", "w") as file:
        json.dump(games, file, indent=4)
  