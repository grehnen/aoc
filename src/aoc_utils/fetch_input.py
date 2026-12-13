import os
from datetime import datetime
from zoneinfo import ZoneInfo

import requests


def fetch_input(file_path: str, verbose: bool = True) -> list[str]:
    year, day = get_date(file_path)
    file_dir = os.path.dirname(os.path.abspath(file_path))
    input_dir = os.path.join(file_dir, "input")
    os.makedirs(input_dir, exist_ok=True)
    filename = os.path.join(input_dir, f"d{day}.txt")
    if os.path.exists(filename):
        if verbose:
            print(f"{filename} already exists. Skipping fetch.")
        return get_file_content(filename)

    session_cookie = os.getenv("SESSION_COOKIE")
    if not session_cookie:
        raise ValueError("SESSION_COOKIE environment variable is not set")

    cookie = {"session": session_cookie}

    url = f"https://adventofcode.com/{year}/day/{day}/input"

    response = requests.get(url, cookies=cookie)
    response.raise_for_status()

    with open(filename, "w") as file:
        file.write(response.text)

    print(f"Content fetched and saved to {filename}")
    return get_file_content(filename)


def get_date(file: str) -> tuple[int, int]:
    filename = os.path.basename(file)
    day = int(
        "".join(filter(str.isdigit, filename))
        or (
            datetime.now(tz=ZoneInfo("America/New_York")).day
            if datetime.now(tz=ZoneInfo("America/New_York")).day <= 25
            else 1
        )
    )

    directory = os.path.basename(os.path.dirname(file))
    year = int(
        "".join(filter(str.isdigit, directory))
        or (
            datetime.now(tz=ZoneInfo("America/New_York")).year
            if datetime.now(tz=ZoneInfo("America/New_York")).month == 12
            else datetime.now(tz=ZoneInfo("America/New_York")).year - 1
        )
    )
    return year, day


def get_file_content(filename: str) -> list[str]:
    with open(filename, "r") as file:
        return file.read().splitlines()
