#Counting in increments

start_val = int(input("Please enter a starting number: "))
end_val = int(input("Please enter where to end: "))
step_val = 5

num = start_val

if num < end_val:
   while num < end_val: 
        print(num) 
        num += step_val 
        
else:
    print("Second integer can't be less than the first.")
    
        
       
    
   

