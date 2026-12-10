# Wi-Fi Password Punchline Sprint — R3

[![Wi-Fi Password Punchline Sprint](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/inikangai14-sys/wi-fi-password-punchline-r3/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/inikangai14-sys/wi-fi-password-punchline-r3/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One-line comedy about Wi-Fi passwords, entered in the
[Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
on [make.fun](https://make.fun).

## The entry

> Changed the Wi-Fi password to 'NoMoreGuests' — my mother-in-law guessed it first try.

The password names its own ban, and the punchline shows that ban failing
at its one job: the very guest it was meant to keep out walks straight in
on the first try. The joke turns on the password and the act of guessing it
— network, router, login — in 85 characters and one breath.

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
(`sha256 82dfe6cdbec4bd7fb2071851e3a98ec0e166fad903fb90886072da571121e75a`,
85 characters, 87 bytes, no trailing newline).

## License

MIT — see [LICENSE](LICENSE).
