import logging
from logger import*
from storage import save_anime,load_anime,export_csv
from anime import add_anime,view_anime,search_anime,Update_anime,delete_anime
from API import search

def main():
    logging.info("anime watch list started")
    logging.debug("anime watch list started")
    logging.critical("anime watch list started")
    logging.error("anime watch list started")
    logging.warning("anime watch list started")
    animelist = load_anime()
    print("loaded Anime List", animelist)
    while True:

        print("1. add")
        print("2. delete")
        print("3. view all")
        print("4. search")
        print("5. update anime")
        print("6. export anime")
        print("7. exit")

        choise = int(input("enter you choise: "))

        if choise == 1:
            #animelist = add_anime(animelist)
            animelist = search(animelist)
        elif choise == 2:
            delete_anime(animelist)
        elif choise == 3:
            view_anime(animelist)
        elif choise == 4:
            search_anime(animelist)
        elif choise == 5:
            Update_anime(animelist)
        elif choise == 6:
            export_csv(animelist)
        elif choise == 7:
            print("thanks for watching animelist")
            break
        else:
            print("Invalid option please try again")

if __name__ == '__main__':
    main()

