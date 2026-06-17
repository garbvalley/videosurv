from pathlib import Path
import time

# 1. Define the target directory path and age threshold
TARGET_DIR = Path("./recording") 
DAYS_THRESHOLD = 1

# Calculate the cutoff timestamp in seconds
cutoff_time = time.time() - (DAYS_THRESHOLD * 24 * 60 * 60)

# 2. Iterate through the directory
# Use TARGET_DIR.rglob("*") instead of .iterdir() if you want to include subdirectories
for file_path in TARGET_DIR.iterdir():
    
    # Ensure we are only targeting files, not directories
    if file_path.is_file():
        
        # Get the last modification time of the file
        file_mod_time = file_path.stat().st_mtime
        
        # 3. Check if the file is older than the threshold
        if file_mod_time < cutoff_time:
            try:
                # Delete the file
                file_path.unlink()
                print(f"Successfully deleted: {file_path.name}")
            except Exception as e:
                print(f"Error deleting {file_path.name}: {e}")
