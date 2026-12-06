import os

ENTRY = "Taxi \u2014 he arrived in the back of a cab at midnight, asleep on the driver's jacket, and never paid the fare."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
