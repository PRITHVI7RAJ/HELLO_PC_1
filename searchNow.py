import webbrowser
import wikipedia

def searchGoogle(query):
    query = query.replace("google", "").strip()
    if not query:
        print("No search query provided.")
        return
    url = f"https://www.google.com/search?q={query}"
    try:
        webbrowser.open(url)
    except Exception as e:
        print(f"Error opening Google: {e}")

def searchYoutube(query):
    query = query.replace("youtube", "").strip()
    if not query:
        print("No search query provided.")
        return
    url = f"https://www.youtube.com/results?search_query={query}"
    try:
        webbrowser.open(url)
    except Exception as e:
        print(f"Error opening YouTube: {e}")

def searchWikipedia(query):
    query = query.replace("wikipedia", "").strip()
    if not query:
        return "No search query provided."
    try:
        result = wikipedia.summary(query, sentences=2)
        print(result)
        return result
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Multiple results found. Please be more specific: {e.options[:5]}"
    except wikipedia.exceptions.PageError:
        return "Sorry, I couldn't find anything on Wikipedia."
    except Exception as e:
        return f"Error fetching Wikipedia: {e}"