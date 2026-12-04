import os

TEXT = "I loved our late-night merges, but you force-pushed my feelings to main and called the conflict a quick patch."


def main() -> None:
    os.makedirs("/output", mode=0o755, exist_ok=True)
    os.chmod("/output", 0o755)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, (TEXT + "\n").encode("utf-8"))
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
