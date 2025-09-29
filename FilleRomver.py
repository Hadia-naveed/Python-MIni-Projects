import os 
import hashlib
def get_file_hash(filepath,algorithm='SHA-256',chunks=8192):
    hasher = hashlib.new(algorithm)
    with open (filepath,'rb') as f:
        while chunk := f.read(chunks):
            hasher.update(chunk)
            
    return hasher.hexdigest()
        

def remove_duplicateFile(foldername):
    hashes = {}
    duplicate=[]
    
    for root,_,files in os.walk(foldername):
        for file_name in files:
            file_path = os.path.join(root,file_name)
            print(file_path)
            try:
                file_hash = get_file_hash(file_path)
                if file_hash in hashes:
                    # Duplicate found
                    print(f"Duplicate: {file_path} (same as {hashes[file_hash]})")
                    print(hashes[file_hash])
                    os.remove(file_path)
                    duplicate.append(file_path)
                else:
                    hashes[file_hash] = file_path
                    print(hashes)

            except Exception as e:
                print(f"Error reading file {file_path}: {e}")
    print("Duplicate removal complete.")
    if duplicate:
        print(f"Removed {len(duplicate)} duplicate files.")
    else:
        print("No duplicates found.")

if __name__ == "__main__":
    foldername = input("Enter folder name:").strip()
    if os.path.exists(foldername):
        remove_duplicateFile(foldername)
        
    else:
        print("Folder doesnot exits")   