import os

# One line, at most 199 characters: the session-expired notice, rewritten
# so the punchline lands on the final words. Written to entry.txt, where
# the judge reads it.
LINE = "Your session expired 4 minutes ago. Your 40-minute application has been filed under 'never happened'. Please log in again and pretend it didn't hurt."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
