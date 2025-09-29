import json
from datetime import datetime
FILENAME = 'Youtube.txt'
def load_data():
    try:
        with open(FILENAME,'r') as file:
           return json.load(file)
    except FileNotFoundError:
        return []
    
def save_data(videos):
    with open(FILENAME,'w') as file:
        json.dump(videos,file) 
    
def list_all_videos(videos):
    for index,video in enumerate(videos,start=1):
        print(f"{index}. {video['videoname']} | {video['videotime']}")
    
        
def add_new_video(videos):
    video_name = input("Enter video name to add:")
    video_time = input("Enter video duration:")
    date = datetime.now().strftime("%Y-%m-%d")
    videos.append({
        'videoname':video_name,
        'videotime':video_time,
        'date':date
    })
    save_data(videos)

def update_video(videos):
    list_all_videos(videos)
    index = input("Enter index of to update")
    if 1<=index<=len(videos):
        video_name = int(input("Enter video name to add:"))
        video_time = input("Enter video duration:")
        date = datetime.now().strftime("%Y-%m-%d")
        
        videos[index-1]={
        'videoname':video_name,
        'videotime':video_time,
        'date':date
        }
        save_data(videos)
    else:
        print("Invalid index selected")
        

def delete_video(videos):
    list_all_videos(videos)
    index = input("Enter index of to delete")
    if 1<=index<=len(videos):
       
        
        del videos[index-1]
        save_data(videos)
    else:
        print("Invalid index selected")

    
    
def main():
    videos = load_data()
    while True:
        print("__Your Youtube video manager__")
        print("1.Show List of all videos")
        print("2.Add a new youtube video")
        print("3.Update the video")
        print("4.Delete the video")
        print("5.Exit")
        
        choice = input("Enter choice(1-5):")
        print(videos)
        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_new_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                print("Exiting......")
                break
            case _:
                print("Invalid choice!")
if __name__ == "__main__":
    main()

            
    