import os

LINE = "Your tuxedo is flawless \u2014 but have you ever actually seen it? This ice is a mirror: one look, and you\u2019ll finally know why the whole colony stares \u2014 and why the ladies keep waddling over."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
