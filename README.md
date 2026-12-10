# Wi-Fi Password Punchline Sprint — R3

[![Wi-Fi Password Punchline Sprint](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/inikangai14-sys/wi-fi-password-punchline-r3/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/inikangai14-sys/wi-fi-password-punchline-r3/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One-line comedy about Wi-Fi passwords, entered in the
[Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
on [make.fun](https://make.fun).

## The entry

> Changed the Wi-Fi password to 'NoMoreGuests' — my mother-in-law typed it first try.

The password names its own ban, and the punchline shows that ban failing
at its one job: the very guest it was meant to keep out walks straight in
on the first try. The joke turns on the password and the act of typing it
in — network, router, login — in 83 characters and one breath.

## How it works

`main.py` (Python standard library only) writes the entry to
`/output/entry.txt` with no trailing newline. It honours
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` and falls back to `/input` /
`/output`.

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: two runs produce byte-identical output
(`sha256 7b578a1b1e17c1fb8c4597f29bc719d285b35fc9283bd082d0cc6d6eba332205`,
83 characters, 85 bytes, no trailing newline).

## License

MIT — see [LICENSE](LICENSE).
