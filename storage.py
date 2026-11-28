from pathlib import Path
import json,csv,logging,logger

DATA_file = Path(__file__).parent/"data"/"anime.json"
'''def save_anime(anime_list):
    with open(DATA_file, "w") as file:
        json.dump(anime_list,file,indent = 4)
'''

def save_anime(anime_list):
    print("Saving to:", DATA_file.resolve())

    with open(DATA_file, "w") as file:
        json.dump(anime_list, file, indent=4)
        logging.info("anime saved")
    

    print("Save completed!")

def load_anime():
    try:
        with open(DATA_file, "r") as file:
            data = json.load(file)

            if isinstance(data,list):
                logging.info("anime loaded")
                return data

            return []
    except (json.JSONDecodeError, FileNotFoundError):
        logging.warning("file is empty or missing")
        return []

def export_csv(animelist):
    csv_path = Path(__file__).parent/"exports"/"anime.csv"
    csv_path.parent.mkdir(parents = True, exist_ok = True)
    logging.info("data converted into cvs format")
    with open(csv_path,"w",newline = "",encoding="utf-8") as file:
        writer = csv.DictWriter(file,fieldnames = ["title","episodes","watched","status"])
        writer.writeheader()
        writer.writerows(animelist)
    print("anime exported successfully!")