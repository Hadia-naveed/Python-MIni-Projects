def RecommendFunc():
    restaurants = {
        "Pizza Hut": {"cuisine": "Italian", "rating": 8.5},
        "China Town": {"cuisine": "Chinese", "rating": 8.9},
        "Biryani House": {"cuisine": "Pakistani", "rating": 9.2},
        "Burger King": {"cuisine": "Fast Food", "rating": 8.0}
    }
    cuisine=input("Enter your favorite cuisine (e.g., Chinese, Italian)")
    
    filtered_cuisine ={name:info for name,info in restaurants.items() if info['cuisine'].lower()==cuisine.lower()}
    
    if filtered_cuisine:
        best_cuisine=max(filtered_cuisine,key=lambda m: filtered_cuisine[m]["rating"])
        print(f"Recommended cuisine:{best_cuisine}\n Ratings:{filtered_cuisine[best_cuisine]['rating']}")
    else:
        print(f"No Restaurent found with cuisine {cuisine}")
        
if __name__ =="__main__":
    RecommendFunc()