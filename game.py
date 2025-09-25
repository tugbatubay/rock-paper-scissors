import random

letters=["r","p","s"]
    


def play():
    
    print("Hi welcome to rock paper scissors".upper())
    print("r is rock , p is paper and s is scissors".upper())
    
    users=0
    computer=0
    while users < 3 and computer < 3:
        
        x=random.choice(letters)
        y=input("Please enter a letter ").lower()
        if y not in letters:
            
        
            print("please enter r or s or p")
        else:
            if y==x:
                print("you both")
            
            elif y=="r" and x=="s" or y=="p" and x=="r" or y=="s" and x=="p":
                
           
                print(f"Yay you win you did {y} and computer did {x}")
                users+=1
            else:
                
           
                print(f"No you lost you did {y} and computer did {x}")
                computer+=1
    if users>computer:
        print()  
        print(f"Yyyyyay you win you {users} computer {computer}".upper())
    elif users<computer:
        print()  
        print(f"Noooo you lost you {users} computer {computer}".upper())
play()   
        