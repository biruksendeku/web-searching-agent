from app import agent
from error import RequestError

try:
    result = agent.run("Search for the best blues musics of all time")

except RequestError as err:
    print(f"Request Failed: {err}")

else:
    print(f"Success: {result}")
