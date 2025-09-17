import os 
import subprocess
import time 
import webbrowser
#import requests
import winreg

#Rastrea los repositorios en 
git_dir = r"C:\Users\ferna\OneDrive\Escritorio\practica github" 
if not os.path.exists(git_dir):
    os.makedirs(git_dir)
    print(f"Created directory: {git_dir}")
repos = [name for name in os.listdir(git_dir)
         if os.path.isdir(os.path.join(git_dir, name)) and
         os.path.exists(os.path.join(git_dir, name, ".git"))]

if repos:
    print("found the following GitHub repositories in ",git_dir)
    for idx, repo in enumerate(repos, 1):
        print(f"{idx}, {repo}")
else: 
    print("No GitHub repositories found in ", git_dir)
    print("please provide a GitHub repository")