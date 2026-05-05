
import shutil
import os
from datetime import datetime

# Define the source path
source_path = r'C:\Users\Set Yusuf\Downloads\Telegram Desktop'

# Define where you want to save the pictures
# This creates a folder named 'Captured_Photos' in the same location as the .exe
destination_path = os.path.join(os.getcwd(), 'Captured_Photos')

def capture_files():
    try:
        # Check if source exists
        if not os.path.exists(source_path):
            print("Source directory not found.")
            return

        # Create destination if it doesn't exist
        if not os.path.exists(destination_path):
            os.makedirs(destination_path)

        # Copy files
        for filename in os.listdir(source_path):
            file_path = os.path.join(source_path, filename)
            if os.path.isfile(file_path):
                shutil.copy(file_path, destination_path)
        
        print(f"Success! Files copied to: {destination_path}")
    
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    capture_files()

