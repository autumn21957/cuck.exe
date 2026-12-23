import os
import sys
import time
import random
import urllib.request
import urllib.parse
import json
import re

# ---------- CONFIG ----------
REQUIRED_PHRASE_1 = "IM A CUCK"
REQUIRED_PHRASE_2 = "IM A SLUT FOR DADDY YUKI"
SEARCH_QUERY = "cuck hentai"
# ----------------------------

CACHE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".cuck_cache")

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def google_image_urls(query, count=10):
    """Scrape Google Images for image URLs (no API key)."""
    q = urllib.parse.quote_plus(query)
    url = f"https://www.google.com/search?q={q}&tbm=isch&hl=en"
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0 Safari/537.36"
    })
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
    except Exception as e:
        print(f"[google] fetch failed: {e}")
        return []

    # Grab both full-size and thumbnail URLs from the HTML
    urls = re.findall(r'https?://[^\s"\']+?\.(?:jpg|jpeg|png|webp)', html, re.I)
    # Dedupe, keep only reasonable ones
    seen, out = set(), []
    for u in urls:
        if u in seen:
            continue
        seen.add(u)
        out.append(u)
        if len(out) >= count:
            break
    return out

def download_random_image():
    """Download a random image into the cache. Returns path or None."""
    os.makedirs(CACHE_DIR, exist_ok=True)
    urls = google_image_urls(SEARCH_QUERY, count=15)
    if not urls:
        return None
    random.shuffle(urls)
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
            })
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = resp.read()
            if len(data) < 2000:
                continue
            ext = ".jpg"
            low = u.lower()
            if ".png" in low:
                ext = ".png"
            elif ".webp" in low:
                ext = ".webp"
            path = os.path.join(CACHE_DIR, f"rand_{random.randint(10000,99999)}{ext}")
            with open(path, "wb") as f:
                f.write(data)
            return path
        except Exception:
            continue
    return None

def render_ascii(path, width=60):
    try:
        from PIL import Image, ImageOps
        img = Image.open(path)
        img = ImageOps.exif_transpose(img)
        w, h = img.size
        # preserve aspect ratio (characters are ~2x tall)
        height = max(1, int(width * h / w * 0.5))
        img = img.resize((width, height)).convert("L")
        chars = " .:-=+*#%@"
        px = img.load()
        for y in range(height):
            line = "".join(chars[px[x, y] * len(chars) // 256] for x in range(width))
            print(line)
    except Exception as e:
        print(f"(image render failed: {e})")

def stare_screen(seconds=5):
    clear()
    print("=" * 60)
    print("  YOU TYPED IT WRONG. STARE AT THIS. CUCK.")
    print("=" * 60)
    path = download_random_image()
    if path:
        print(f"\n[random cuck hentai loaded: {os.path.basename(path)}]\n")
        render_ascii(path, width=60)
    else:
        print("\n(no image found — imagine your cuck hentai here)")
    print("\nStaring...")
    for _ in range(seconds):
        print(".", end="", flush=True)
        time.sleep(1)
    print("\nDone. Try again.")

def type_check(prompt, required):
    clear()
    print("=" * 60)
    print(prompt)
    print("=" * 60)
    print(f'Type exactly: "{required}"')
    typed = input("> ").strip()
    return typed == required

def main():
    clear()
    print("Welcome. You will now prove yourself.\n")

    if not type_check("PHASE 1: DECLARE YOURSELF.", REQUIRED_PHRASE_1):
        stare_screen()
        sys.exit("Wrong. Close. Rerun to try again.")

    clear()
    print("Phase 1 correct. All tit images are now censored.\n")
    for fake in ["tits_1.jpg", "tits_2.jpg", "hentai_tits_1.jpg", "real_tits.jpg"]:
        print(f"[CENSORED IMAGE] tits suppressed: {fake}")

    input("\nPress ENTER to continue...")

    if not type_check("PHASE 2: FINAL DECLARATION.", REQUIRED_PHRASE_2):
        stare_screen()
        sys.exit("Wrong. Close. Rerun to try again.")

    clear()
    print("You did it. Forced close in 3...")
    for i in range(3, 0, -1):
        print(i)
        time.sleep(1)
    clear()
    print("cu.")
    time.sleep(1)
    sys.exit(0)

if __name__ == "__main__":
    main()
