import hashlib
import json
import os

# --- EDIT THESE TWO LINES WITH YOUR GITHUB DETAILS ---
GITHUB_USERNAME = "gamezworld"
REPO_NAME = "build_github"
# -----------------------------------------------------

PAYLOAD_DIR = "payloads"
OUTPUT_FILE = "payloads.json"

def build_manifest():
    os.makedirs(PAYLOAD_DIR, exist_ok=True)
    base_url = f"https://{GITHUB_USERNAME}.github.io/{REPO_NAME}"
    payloads = []

    for fname in sorted(os.listdir(PAYLOAD_DIR)):
        if fname.lower().endswith((".elf", ".bin")):
            fpath = os.path.join(PAYLOAD_DIR, fname)
            with open(fpath, "rb") as f:
                sha256 = hashlib.sha256(f.read()).hexdigest()

            clean_id = os.path.splitext(fname)[0].lower().replace(" ", "-")
            payloads.append({
                "id": clean_id,
                "name": os.path.splitext(fname)[0],
                "filename": fname,
                "url": f"{base_url}/{PAYLOAD_DIR}/{fname}",
                "sha256": sha256,
                "description": "Hosted on GitHub Pages",
                "version": "1.0",
                "category": "GitHub Host"
            })

    manifest = {
        "name": f"{GITHUB_USERNAME} PS5 Payloads",
        "payloads": payloads
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
        json.dump(manifest, out, indent=2)

    print(f"Generated {OUTPUT_FILE} with {len(payloads)} payload(s).")
    print(f"Once pushed to GitHub with Pages enabled, add this URL to pldmgr:")
    print(f"  {base_url}/{OUTPUT_FILE}")

if __name__ == "__main__":
    if GITHUB_USERNAME == "YOUR_GITHUB_USERNAME":
        print("WARNING: Open build_github.py and set your GITHUB_USERNAME and REPO_NAME first!")
    build_manifest()
