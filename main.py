import os

TEXT = "When the Wi-Fi dies, I'll open the junk drawer, hand everyone one mystery cable, and make them defend it in court as the charger we lost in 2019."

def write_entry():
    """Write the single-sentence entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return entry_path


def main():
    write_entry()

if __name__ == "__main__":
    main()
