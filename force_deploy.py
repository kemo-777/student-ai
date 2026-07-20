from huggingface_hub import HfApi
import os
token = input('1. Enter Token: ').strip()
user = input('2. Enter Username: ').strip()
repo = f'{user}/student-ai-app'
api = HfApi(token=token)
print('?? Clearing old config...'); api.delete_file(path_in_repo='README.md', repo_id=repo, repo_type='space')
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
print('?? Uploading clean configuration...'); api.upload_file(path_or_fileobj='README.md', path_in_repo='README.md', repo_id=repo, repo_type='space')
print('? FIXED! Check your link now!')
