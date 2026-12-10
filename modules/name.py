import requests

SITES = {
    "GitHub":    "https://github.com/{}",
    "Reddit":    "https://www.reddit.com/user/{}",
    "Instagram": "https://www.instagram.com/{}",
    "Telegram":  "https://t.me/{}",
    "TikTok":    "https://www.tiktok.com/@{}",
    "Twitter/X": "https://x.com/{}",
}

def name_search(name: str, timeout: int):
    headers = {"User-Agent": "Mozilla/5.0"}
    for site, url in SITES.items():
        full_url = url.format(name)          # готовый URL — считаем ОДИН раз
        try:
            r = requests.get(full_url, headers=headers, timeout=timeout)
            mark = "[+]" if r.status_code == 200 else "[-]"
            print(f"{mark} {site}: {full_url}")
        except requests.Timeout:
            # специфичное — ВЫШЕ общего, иначе никогда не сработает
            print(f"[-] {site}: timeout")
        except requests.RequestException:
            print(f"[-] {site}: {full_url}")