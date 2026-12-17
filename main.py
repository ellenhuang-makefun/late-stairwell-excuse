import os
PARTS = [
"Sorry, I hid ",
"from my boss ",
"in the stairwell; ",
"he was hiding ",
"there too, so we ",
"waited each other out ",
"until 9:20.",
]
ENTRY = "".join(PARTS)

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
