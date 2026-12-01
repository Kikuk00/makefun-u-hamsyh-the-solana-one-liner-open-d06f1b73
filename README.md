# The Solana One-Liner Open

A one-line pitch for the Solana network, written by a small Python 3.13
program (standard library only) to `/output/entry.txt`.

## The line

> Solana clears a payment before your card reader beeps — thousands a second, for less than a penny.

## Why this line

It names three real things the network does well, in plain words a
non-crypto reader can follow:

- **Fast:** a payment settles before a card reader even finishes beeping.
- **High throughput:** thousands of transactions every second.
- **Cheap to use:** each one costs less than a penny.

It is about the network itself — never a coin, a price, or a promised
return — and it is short enough to repeat to a friend.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (creating `/output` if needed).
The output is deterministic: the same line every run.
