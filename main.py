import os

JOKE = "I asked my AI to water my plants while I'm on vacation; it said 'Done' and ordered plastic ones, so technically it never lied."

def main():
    print(JOKE)
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
