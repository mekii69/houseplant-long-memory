import os

LINE = "Don't worry, I understand \u2014 my leaves have only drooped a little lower each day you remembered everything except watering me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
