from pathlib import Path

TEXT = "A 2026 Wi-Fi router: a small blinking box that carried the household internet through the air, and was restarted whenever it stopped doing so."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
