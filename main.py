import os

# Joke mechanics: the cold alert format (time, amount, merchant, balance)
# grounds it as a real bank text before any punchline arrives.

# The account then breaks character just enough to judge its owner:
# "not your accomplice" gives it a voice, and the bathtub line is the
# surprise twist that makes the impulse purchase feel truly pointless.
ENTRY = "2:04 AM ALERT: $64.99 to KayakzDirect, balance $9.31. I'm your bank account, not your accomplice. Also, you don't own a bathtub."


# Deterministic, standard library only: always writes the same entry.
def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
