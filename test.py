from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

# res = tavily_search("Best Hotels in Sholinghur")

# print(res)

rs = search_flights("Plan a 7 days Korea trip from bangalore")
print(rs)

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
