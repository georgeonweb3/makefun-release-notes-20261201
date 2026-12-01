import os

LINE = "v0.9.4 \u2014 Patched 'I'll start Monday' for the 212th time. Regression: Monday still arrives with the same body attached."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
