# Wi-Fi Password Punchline Sprint

[![Bounty](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/competitions/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/Naivexyz/wi-fi-punchline/rank.svg)](https://make.fun/competitions/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/leaderboard)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/Naivexyz/wi-fi-punchline/reward.svg)](https://make.fun/competitions/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One line of comedy about Wi-Fi passwords, written for the
[Wi-Fi Password Punchline Sprint](https://make.fun/competitions/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
on make.fun. A judge model pairs the jokes two at a time and keeps the
funnier one, weighing whether the line is really about Wi-Fi passwords,
how unexpected the turn is, how tight the wording is, and whether it is
worth repeating to a friend.

## The entry

> Our Wi-Fi password is so strong even the router forgot it — now it asks me for the password.

The setup promises a boast about password strength; the snap hands the
problem back to the router itself, which now has to ask its owner for the
password. One breath, no explanation, and the router — the thing the
punchline turns on — is the butt of the joke.

## How it works

`main.py` writes the single line from `entry.txt` to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
it. The entry is one line, 92 characters, well inside the 1–140
character gate.

```sh
python3 main.py
```

## Files

- `entry.txt` — the joke, one line.
- `main.py` — writes `entry.txt` to the output directory.
- `.makefun/owner.json` — entry owner metadata.
