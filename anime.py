import logging,logger


class InvalidEpisodeError(Exception):
    pass

def add_anime(anime_list,Data):


    while True:
        try:
            watched = int(input("enter watched episode")) 
            if watched > Data["episodes"]:
                raise InvalidEpisodeError("watched episode cannot exceed total episodes")
               
            elif watched < 0:
                raise InvalidEpisodeError("watched episode cannot be negetive")
                
            else:
                break
        except ValueError:
            print("please put valid number")
        except InvalidEpisodeError as error:
            print(error)

    if Data["episodes"] == watched:
        status = "Completed"
    elif watched == 0:
        status = "planing to watch"
    elif Data["episodes"] > watched:
        status = "Watching"

    anime = {

        "title": Data["title"],
        "episodes": Data["episodes"],
        "watched": watched,
        "status": status
    }
    print("anime dic updated")
    anime_list.append(anime)

    return anime_list

def view_anime(anime_list):
    if not anime_list:
        print("your watchlist is empty")
        return
    print("=\n===========MY ANIME WATCHLIST============")
    for index,anime in enumerate(anime_list, start = 1):
        print(f"\n{index}. {anime['title']}")
        print(f"     episodes: {anime['watched']}/{anime['episodes']}")
        print(f"     status: {anime['status']}")
    print("=\n=========================================")

def search_anime(anime_list):
    search = input("write name of anime you want to search")
    for anime in anime_list:
        if search.lower() == anime["title"].lower():
            print(anime["title"])
            print(f"episodes: {anime['episodes']}")
            print(f"watched: {anime['watched']}")
            print(f"status: {anime['status']}")
            return
    logging.info("anime not found in watchlist")
    print(f"didnt find '{search}' in you watchlist")

from storage import save_anime

def Update_anime(animelist):
        search = input("write name of anime you have to update")
        for anime in animelist:
            if search.lower() == anime["title"].lower():
                try:
                    new_progress = int(input("on wich episode you are"))
                    if new_progress < 0:
                        print("you cant put negetive number")
                        return
                    if new_progress <= anime["episodes"]:
                        anime["watched"] = new_progress
                        if anime["episodes"] == anime["watched"]:
                            anime["status"] = "Completed"
                        elif anime["watched"] == 0:
                            anime["status"] = "planing to watch"
                        elif anime["episodes"] > anime["watched"]:
                            anime["status"] = "Watching"
                        save_anime(animelist)
                        logging.info("anime saved")
                        return
                    else:
                        print("watched episodes can't be greater than total episodes")
                        raise ValueError("watched episodes can't be greater than total episodes")
                        
                except ValueError:
                    print("invalid output")
                    return
            
        print("anime not found in your watched list")

def delete_anime(animelist):
    search = input("write title of anime you want to delete")
    for anime in animelist:
        if search.lower() == anime["title"].lower():
            animelist.remove(anime)
            logging.info("anime removed")
            save_anime(animelist)
            print("anime removed succesfully")
            return
    print("anime not find cheack for typo if any")


