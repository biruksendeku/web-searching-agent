import requests
from src.app import agent

try:
    result = agent.run("Search for the best John O'Leary's blues musics of all time")

# except RequestError as err:
#     raise RecursionError(f"Request Failed: {err}") from err

except requests.exceptions.Timeout as err:
    raise requests.exceptions.Timeout("The request timed out. Please try again later.")

except requests.exceptions as err:
    raise requests.exceptions(f"Error fetching: {str(err)}")

except Exception as err:
    raise Exception(f"An unexpected error occured: {str(err)}")

else:
    print(f"Success: {result}")
