import os
import glob

SITE_DIR = r"C:\Users\emirh\Desktop\iş\ümraniye\ümraniye_mutfak_dolabi"
AW_TAG = "gtag('config', 'AW-10797187500');"

def update_html_files():
    html_files = glob.glob(os.path.join(SITE_DIR, "*.html"))
    updated_count = 0
    already_has_count = 0

    for filepath in html_files:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        if "AW-10797187500" in content:
            already_has_count += 1
            continue

        if "gtag('config', 'G-RJLE8BCT9H');" in content:
            new_content = content.replace(
                "gtag('config', 'G-RJLE8BCT9H');",
                "gtag('config', 'G-RJLE8BCT9H');\n    gtag('config', 'AW-10797187500');"
            )
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(new_content)
            updated_count += 1
        elif "gtag('config', 'GT-5RM8Z5NJ');" in content:
            new_content = content.replace(
                "gtag('config', 'GT-5RM8Z5NJ');",
                "gtag('config', 'GT-5RM8Z5NJ');\n    gtag('config', 'AW-10797187500');"
            )
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(new_content)
            updated_count += 1
        else:
            print(f"Skipping {os.path.basename(filepath)} - no gtag config found")

    print(f"Done! Updated: {updated_count}, Already had: {already_has_count}, Total files: {len(html_files)}")

if __name__ == "__main__":
    update_html_files()

