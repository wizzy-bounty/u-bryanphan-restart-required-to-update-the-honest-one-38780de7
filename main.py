import os

LINE = "Restart Required: We could have restarted while you were getting coffee. We waited until tab 37 of 40 held the paragraph you can't rewrite. The update, unlike your work, will be backed up."


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
