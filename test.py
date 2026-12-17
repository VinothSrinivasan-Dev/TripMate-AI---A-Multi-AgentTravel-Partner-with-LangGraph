# from tools.tavily_tool import tavily_search
# from tools.flight_tool import search_flights
# from backend import run_travel_agent
import asyncio
from mcp_client import get_all_tools
# res = tavily_search("Best Hotels in Sholinghur")

# print(res)

# rs = search_flights("Plan a 7 days Korea trip from bangalore")
# print(rs)

# import os
# import requests
# from dotenv import load_dotenv

# load_dotenv()

# key = os.getenv("AVIATIONSTACK_API_KEY")

# response = requests.get(
#     "https://api.apilayer.net/aviationstack/v1/flights",
#     params={"access_key": key, "dep_iata": "MAA", "limit": 5},
#     timeout=20,
# )

# print("Status:", response.status_code)
# print(response.json())


# user_input = input("Enter your travel query: ")
# response = run_travel_agent(user_input=user_input, thread_id="test_user")

# print("\nFInal Response:\n")
# print(response["answer"])


# Mcp Client Test
if __name__ == "__main__":
    asyncio.run(get_all_tools())
