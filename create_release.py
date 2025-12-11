import os
import shutil
import subprocess
import sys
from datetime import datetime

def create_release():
    print("🕵️‍♂️ Initiating top-secret joke deployment sequence...")
    print("🧹 Cleaning up previous joke evidence...")
    
    # Clean up previous builds
    for folder in ['build', 'dist']:
        if os.path.exists(folder):
            shutil.rmtree(folder)
    
    # Build the executable
    print("🔨 Crafting the ultimate joke delivery system...")
    subprocess.run([
        'pyinstaller',
        '--onefile',
        '--windowed',
        '--icon=cia_icon.ico',
        '--name=CIA_Intel_Security_Tool',
        'CIA.py'
    ], check=True)
    
    # Create release directory
    version = datetime.now().strftime("%Y.%m.%d")
    release_dir = f"YourMamaJokes_v{version}"
    os.makedirs(release_dir, exist_ok=True)
    
    # Copy necessary files
    print("📦 Packing up the laughs...")
    shutil.copy('dist/CIA_Intel_Security_Tool.exe', f"{release_dir}/YourMamaJokes_v{version}.exe")
    shutil.copy('README.md', f"{release_dir}/")
    shutil.copy('LICENSE', f"{release_dir}/")
    
    # Create a zip file
    print("Creating release archive...")
    shutil.make_archive(release_dir, 'zip', '.', release_dir)
    
    print(f"\n🎉 Joke deployment successful! Check out: {release_dir}.zip")
    print("\n🚀 Next steps to spread the laughter:")
    print(f"1. Go to https://github.com/CodingChickenWithACrown/CIA-Intel-Security/releases/new")
    print(f"2. Tag version: v{version}")
    print(f"3. Title: Your Mama Joke Generator v{version}")
    print(f"4. Attach: {release_dir}.zip")
    print("5. Add some funny release notes")
    print("6. Publish and prepare for takeoff!")

if __name__ == "__main__":
    create_release()
