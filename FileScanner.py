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
    for root,_,files in os.walk(Folder_name):
        for file in files:
            file_path=os.path.join(root,file)
            
        _,ext = os.path.splitext(file)
        print(ext)
        
        if ext in categories:
            new_folder=os.path.join(Folder_name,categories[ext])
            os.makedirs(new_folder,exist_ok=True)
            shutil.move(file_path,os.path.join(new_folder,file))
            
            
        
Scanner("pythonlab")