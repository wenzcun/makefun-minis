import os

ENTRY = "2 AM. Again. I'm a fridge, not a therapist \u2014 leftovers don't cook themselves. Eat or sleep, genius."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
