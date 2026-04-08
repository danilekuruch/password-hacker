# Password Timing Attack (Async Python)

Educational project demonstrating a timing attack against a vulnerable authentication server.

## Features

- Async socket communication using asyncio
- Login enumeration
- Timing attack for password discovery
- Case permutation dictionary attack
- Infinite brute-force fallback

## Technologies

- Python
- asyncio
- sockets
- itertools

## How it works

1. The program enumerates possible logins.
2. Once a valid login is detected, a timing attack is used.
3. The server response delay reveals correct password prefixes.

Attacker
   │
   │ JSON request
   ▼
Vulnerable Auth Server
   │
   │ Response delay leaks info
   ▼
Timing Attack Engine
   │
   ├─ detect valid login
   ├─ measure baseline latency
   └─ brute-force password using delay

## Run

```bash
python -m password_hacker.cli localhost 9090