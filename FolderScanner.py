#Write a script that scans a folder and moves files into subfolders (.jpg → Images, .mp3 → Music, etc.).
import os
import shutil
def Scanner(Folder_name):
    categories = {
        ".jpg": "Images",
        ".jpeg": "Images",
        ".png": "Images",
        ".mp3": "Music",
        ".mp4": "Videos",
        ".pdf": "Documents"
    }
    try:
        for root,_,files in os.walk(Folder_name,topdown=False):
            for file in files:
                file_path=os.path.join(root,file)
                
                _,ext = os.path.splitext(file)
                ext = ext.lower()
                
                if ext in categories:
                    
                    new_folder=os.path.join(Folder_name,categories[ext])
                    os.makedirs(new_folder,exist_ok=True)
                    shutil.move(file_path,os.path.join(new_folder,file))
            if root!=Folder_name and not os.listdir(root):
                os.rmdir(root)
                print(f"Deleted empty folder: {root}")
    except Exception as e:
        print(f"Error: {e}")
        
             