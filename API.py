import requests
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
            logging.Warning("anime not found")
            return animelist

        print("debug function continued")
        #print("Anime data:", anime_data)
        #print(data)
        #print(anime_data)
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
            """animelist.append({
                "title" : anime["title"],
                "episodes" : anime["episodes"],
                "watched": 0,
                "status" : "watching"
                })
            save_anime(animelist)
            print("anime saved successfully")"""

    except requests.exceptions.Timeout:
        print("timeout please try again")
        return animelist
    except requests.exceptions.HTTPError as Error:
        print("HTTPError : ", Error)
        return animelist
    except requests.exceptions.ConnectionError:
        print("cheack your internet connection and try again")
        return animelist
    except requests.exceptions.RequestException as Error:
        print(Error)
        return animelist
        





    

