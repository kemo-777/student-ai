import requests
import os
import zipfile
import io

api_key = input("1. Enter Render API Key: ").strip()
headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}

print("🔍 Fetching your Render Owner ID...")
user_res = requests.get("https://api.render.com/v1/owners", headers=headers)
if user_res.status_code >= 300:
    print(f"❌ Error fetching owner ID: {user_res.text}")
    exit()
owner_id = user_res.json()[0]["owner"]["id"]

print("📦 Compiling project files...")
zip_buffer = io.BytesIO()
with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED) as zip_file:
    for root, dirs, files in os.walk("."):
        if any(p in root for p in ["node_modules", ".venv", ".git"]): continue
        for file in files:
            if file in ["render.py", "render_deploy.py"]: continue
            local_path = os.path.join(root, file)
            remote_path = os.path.relpath(local_path, ".")
            zip_file.write(local_path, remote_path)
zip_buffer.seek(0)

print("🚀 Creating Web Service on Render...")
payload = {
    "name": "student-ai-app", 
    "type": "web_service", 
    "env": "python", 
    "ownerId": owner_id,
    "serviceDetails": {
        "env": "python",
        "plan": "free",
        "buildCommand": "pip install -r requirements.txt", 
        "startCommand": "streamlit run src/main.py --server.port 10000 --server.address 0.0.0.0"
    }
}
r = requests.post("https://api.render.com/v1/services", headers=headers, json=payload)

if r.status_code >= 300: 
    print(f"❌ Error: {r.text}")
else:
    svc_id = r.json()["id"]
    res = requests.post(f"https://api.render.com/v1/services/{svc_id}/deploys", headers=headers, files={"zip": ("project.zip", zip_buffer, "application/zip")})
    if res.status_code < 300: 
        print("\n" + "="*40)
        print(f"🔥 SUCCESS! Your app is deploying live on Render!")
        print(f"🔗 Live URL: {r.json()['serviceDetails']['url']}")
        print("="*40)
    else: 
        print(f"❌ Upload failed: {res.text}")
