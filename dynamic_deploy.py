from huggingface_hub import HfApi
import os
token = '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'
user = 'KAREEMAMR'
repo = f'{user}/student-ai-app'
api = HfApi(token=token)
readme = f'''---
title: Student Ai App
emoji: \\U0001F60E
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.40.0
app_file: src/main.py
pinned: false
---'''
with open('README.md', 'w', encoding='utf-8') as f: f.write(readme.encode('utf-8').decode('unicode_escape'))
print('?? Uploading ALL project files structure...'); uploaded = 0
for root, dirs, files in os.walk('.'):
    if any(p in root for p in ['node_modules', '.venv', '.git']): continue
    for file in files:
        if file.endswith('.py') or file in ['requirements.txt', 'Dockerfile', 'README.md', 'student_final_stable.db']:
            local_path = os.path.join(root, file)
            remote_path = os.path.relpath(local_path, '.').replace('\\\\', '/')
            try:
                api.upload_file(path_or_fileobj=local_path, path_in_repo=remote_path, repo_id=repo, repo_type='space')
                print(f'? Uploaded: {remote_path}'); uploaded += 1
            except Exception as e: print(f'? Error uploading {remote_path}: {e}')
print(f'?? DONE! Total {uploaded} files fully synchronised. Check the link now!')
