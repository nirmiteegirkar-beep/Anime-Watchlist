from pathlib import Path
import json,csv

DATA_file = Path(__file__).parent/"data"/"anime.json"
'''def save_anime(anime_list):
    with open(DATA_file, "w") as file:
        json.dump(anime_list,file,indent = 4)
'''

def save_anime(anime_list):
    print("Saving to:", DATA_file.resolve())

    with open(DATA_file, "w") as file:
        json.dump(anime_list, file, indent=4)

    print("Save completed!")

def load_anime():
    try:
        with open(DATA_file, "r") as file:
            data = json.load(file)

            if isinstance(data,list):
                return data

            return []
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def export_csv(animelist):
    csv_path = Path(__file__).parent/"exports"/"anime.csv"
    csv_path.parent.mkdir(parents = True, exist_ok = True)
    with open(csv_path,"w",newline = "",encoding="utf-8") as file:
        writer = csv.DictWriter(file,fieldnames = ["title","episodes","watched","status"])
        writer.writeheader()
        writer.writerows(animelist)
    print("anime exported successfully!")