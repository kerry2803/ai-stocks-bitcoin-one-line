import os

ENTRY = "AI stocks win by 4pm ET 17 Dec 2027: Oracle's backlog is cash first—prepaid compute covers 68% of datacentre spend by Feb 2027; wrong if cancellations exceed 12.4% by 30 Jun 2027."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY and len(ENTRY) <= 180


if __name__ == "__main__":
    main()
