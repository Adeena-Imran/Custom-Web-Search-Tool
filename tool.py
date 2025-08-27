from tavily import TavilyClient
import os
from dotenv import load_dotenv
from agents import function_tool

load_dotenv()
tavily_api_key = os.getenv("TAVILY_API_KEY")

tavily_client = TavilyClient(api_key=tavily_api_key)

@function_tool
def search_web(query:str) ->str:
    result = tavily_client.search(query) #search web using tavily
    if result and  result.get("results"):
        return result["results"][0]["content"]  # return first result summary
    return "No results found."