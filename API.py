import requests, logging, logger
from storage import load_anime,save_anime
from anime import add_anime
def search(animelist):
    url = "https://graphql.anilist.co"
    anime = input("enter anime title")
    query = """
    query ($search : String){
        Media(search: $search, type: ANIME){
    
            id
            title{
                romaji
                english
            }
            episodes
            averageScore
        }
    }
    """

    try:
        logging.info("searching anime using anilist api")
        response = requests.post(
            url,
            json = {"query" : query,
                "variables" : {
                    "search" : anime
                    }
                },
                timeout = 10
    
        )
        

        response.raise_for_status()

        data = response.json()
        #print("API response:", data)

        anime_data = data["data"]["Media"]
        print("API DATA:", anime_data)
        print("ANIME LIST BEFORE:", animelist)
        

        if anime_data is None:
            logging.warning("anime not found")
            return animelist

        
        anime = {"id": anime_data["id"],
            "title": anime_data["title"]["english"] or anime_data["title"]["romaji"],
            "episodes": anime_data["episodes"],
            "score": anime_data["averageScore"]}

        #animelist = load_anime()
        if any(a["title"].lower() == anime["title"].lower() for a in animelist):
            print("anime exists")
            return animelist
        else:
            add_anime(animelist,anime)
            return animelist


    except requests.exceptions.Timeout:
        logging.warning("AniList API request timed out")
        print("timeout please try again")
        return animelist
    except requests.exceptions.HTTPError as Error:
        logging.error("HTTP error: $s", Error)
        print("HTTPError : ", Error)
        return animelist
    except requests.exceptions.ConnectionError:
        print("cheack your internet connection and try again")
        logging.error("Connection error while accessing AniList")
        return animelist
    except requests.exceptions.RequestException as Error:
        logging.error("request fail")
        print(Error)
        return animelist
        





    

