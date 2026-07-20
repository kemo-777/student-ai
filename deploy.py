from huggingface_hub import HfApi
import os
token = input('1. Enter your HF Token (Write type): ').strip()
user = input('2. Enter your HF Username: ').strip()
readme_content = f'''---
title: Student Ai App
emoji: \\U0001F60E
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.40.0
app_file: src/main.py
pinned: false
---'''
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_content.encode('utf-8').decode('unicode_escape'))
print('? Uploading and configuring your Streamlit App...')
api = HfApi(token=token)
for root, dirs, files in os.walk('.'):
    if 'node_modules' in dirs: dirs.remove('node_modules')
    if '.venv' in dirs: dirs.remove('.venv')
    for file in files:
        if file.endswith('.py') or file in ['requirements.txt', 'Dockerfile', 'README.md']:
            local_path = os.path.join(root, file)
            remote_path = os.path.relpath(local_path, '.').replace('\\\\', '/')
            api.upload_file(path_or_fileobj=local_path, path_in_repo=remote_path, repo_id=f'{user}/student-ai-app', repo_type='space')
print('? DONE! Everything is fully fixed and ready!')
