from client_api import APIError, ClientAPI
from client_api.config import Config


def main() -> None:
    config = Config()
    client = ClientAPI(api_key=config.nfl_api_key)

    try:
        teams = client.get_teams()

    except APIError as error:
        print(f"Error: {error}.")
        return

    for team in teams:
        print(team.full_name, team.abbreviation)


if __name__ == "__main__":
    main()
