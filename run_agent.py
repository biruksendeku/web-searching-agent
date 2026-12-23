from src.app import agent
from src.error import RequestError

try:
    result = agent.run("Search for the best John O'Leary's blues musics of all time")

except RequestError as err:
    raise RecursionError(f"Request Failed: {err}") from err

else:
    print(f"Success: {result}")
