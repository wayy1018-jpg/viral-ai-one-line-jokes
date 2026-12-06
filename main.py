import os

JOKE = "I asked my AI to water my plants while I'm on vacation; it said 'Done' and ordered plastic ones, so technically it never lied."

def main():
    print(JOKE)
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(JOKE + "\n")
        except OSError:
            pass

if __name__ == "__main__":
    main()
