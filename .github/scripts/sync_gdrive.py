import json
import os
import pathlib
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT_FOLDER_ID = "1EccXT1r01-lHxccsKYZq6U8eMgradkU4"
REPO_DIR = pathlib.Path(__file__).resolve().parents[2]
TXT_EXTS = {".lean", ".py", ".json", ".txt", ".rs", ".cpp", ".c", ".h", ".toml"}


def get_access_token() -> str:
    cfg = json.loads(os.environ["GDRIVE_TOKEN_JSON"])
    tok = cfg["token"]
    refresh_token = tok.get("refresh_token")
    if not refresh_token:
        return tok["access_token"]

    body = urllib.parse.urlencode(
        {
            "client_id": cfg["client_id"],
            "client_secret": cfg["client_secret"],
            "refresh_token": refresh_token,
            "grant_type": "refresh_token",
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        "https://oauth2.googleapis.com/token",
        data=body,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        res = json.loads(resp.read().decode("utf-8"))
    return res["access_token"]


def gdrive_get(url: str, access_token: str) -> bytes:
    delay = 5
    for attempt in range(6):
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {access_token}"})
        try:
            with urllib.request.urlopen(req) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 500, 502, 503) and attempt < 5:
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            raise


def list_children(folder_id: str, access_token: str) -> list[dict]:
    items: list[dict] = []
    page_token = None
    while True:
        params = {
            "q": f"'{folder_id}' in parents and trashed = false",
            "fields": "nextPageToken, files(id, name, mimeType)",
            "pageSize": "1000",
        }
        if page_token:
            params["pageToken"] = page_token
        url = "https://www.googleapis.com/drive/v3/files?" + urllib.parse.urlencode(params)
        data = json.loads(gdrive_get(url, access_token).decode("utf-8"))
        items.extend(data.get("files", []))
        page_token = data.get("nextPageToken")
        if not page_token:
            break
    return items


def sync_folder(folder_id: str, local_dir: pathlib.Path, access_token: str) -> int:
    local_dir.mkdir(parents=True, exist_ok=True)
    updated = 0
    for item in list_children(folder_id, access_token):
        fid = item["id"]
        name = item["name"]
        mime = item["mimeType"]

        if mime == "application/vnd.google-apps.folder":
            updated += sync_folder(fid, local_dir / name, access_token)
            continue

        if mime == "application/vnd.google-apps.document":
            suffix = pathlib.Path(name).suffix.lower()
            if suffix in TXT_EXTS:
                export_mime = "text/plain"
                dest = local_dir / name
            elif suffix == ".md":
                export_mime = "text/markdown"
                dest = local_dir / name
            elif suffix == "":
                export_mime = "text/markdown"
                dest = local_dir / f"{name}.md"
            else:
                export_mime = "text/plain"
                dest = local_dir / name

            url = f"https://www.googleapis.com/drive/v3/files/{fid}/export?" + urllib.parse.urlencode(
                {"mimeType": export_mime}
            )
            content = gdrive_get(url, access_token).decode("utf-8", errors="replace").lstrip("\ufeff").replace("\r\n", "\n")
            if not dest.exists() or dest.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n") != content:
                dest.write_text(content, encoding="utf-8", newline="\n")
                updated += 1
            continue

        if mime.startswith("application/vnd.google-apps."):
            continue

        url = f"https://www.googleapis.com/drive/v3/files/{fid}?alt=media"
        raw = gdrive_get(url, access_token)
        dest = local_dir / name
        if not dest.exists() or dest.read_bytes() != raw:
            dest.write_bytes(raw)
            updated += 1

    return updated


def main() -> None:
    access_token = get_access_token()
    updated = sync_folder(ROOT_FOLDER_ID, REPO_DIR, access_token)
    print(f"Cloud sync finished (updated_files={updated}).")


if __name__ == "__main__":
    main()
