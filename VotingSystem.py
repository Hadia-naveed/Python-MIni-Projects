import os
candidates = ['alice','peter','tim','tom']
votes = {candidate:0 for candidate in candidates}
voted_persons=[]

if(os.path.exists('vote.txt')):
    with open ("vote.txt","r") as f:
        for line in f:
           name, count = line.strip().split(":")
           votes[name]=int(count)
    
if(os.path.exists('voter.txt')):
    with open ("voter.txt","r") as f:
        for line in f:
           name = line.strip()
           voted_persons.append(name)
    

while True:
    name = input("Enter your name:").strip().lower()

    if name in voted_persons:
        print("You have already voted.")
        print('Next Voter')
        continue
        
    print("__CANDIDATES THIS ELECTION__")
    for candidate in candidates:
        print(f"- {candidate}")
    candidate_name = input("Enter candidate name to vote :").strip().lower()
    if candidate_name not in candidates:
        print("This candidate is not valid.Plz select form above options.")
        continue
    
    
    votes[candidate_name]+=1  
    voted_persons.append(name)
    
    #Save the updated votes in file
    with open("vote.txt",'w') as f:
        for key ,value in votes.items():
          f.write(f"{key}: {value}\n")
          
    #Save the voted users in file
    with open ("voter.txt",'a') as f:
        f.write(f"{name} \n")
        
    
    

    print("__Result__")
    for key ,value in votes.items():
        print(f"{key}: {value}")
        
    another = input("\nDo you want to continue voting? (yes/no): ").strip().lower()
    if another != 'yes':
        break




