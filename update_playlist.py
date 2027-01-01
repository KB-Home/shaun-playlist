import json
import subprocess

PLAYLIST_URL = "https://www.youtube.com/watch?v=Tet0GDaIAGs&list=PLUlnvCyZAcjo"
OUTPUT_FILE = "playlist.w3u"

def fetch_youtube_playlist(url):
    cmd = [
        "yt-dlp",
        "--flat-playlist",
        "--dump-single-json",
        url
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(result.stdout)

def build_w3u():
    data = fetch_youtube_playlist(PLAYLIST_URL)
    playlist_title = data.get("title", "Shaun the Sheep")
    entries = data.get("entries", [])

    stations = []
    for item in entries:
        video_id = item.get("id")
        title = item.get("title")
        if not video_id or title in ("[Deleted video]", "[Private video]"):
            continue

        stations.append({
            "name": title,
            "image": f"https://ytimg.com{video_id}/hqdefault.jpg",
            "url": f"https://www.youtube.com/watch?v={video_id}",
            "playInNatPlayer": "true"
        })

    w3u_data = {
        "name": playlist_title,
        "author": "GitHub Auto Playlist",
        "image": stations[0]["image"] if stations else "",
        "stations": stations
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(w3u_data, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    build_w3u()
