
import random
def ai_move(current):
    for move in [1,2,3,4,5,6]:
        if current + move ==20:
            return move

    return random.choice([1,2,3,])

def user_move(current):
    for move in [1,2,3,4,5,6]:
            if current + move ==20:
                return move
    return 


current = 0



while current < 20:


    user = int(input("enter the no."))
    
    
    if user not in [1,2,3,4,5,6]:
         print("enter the valid no.")

    else:
        current = current+user

    print("u selected user" ,user)
    print("your current move is " ,current)
    if current >=20:
         print("user wins")
         break

    # if current ==20:
    #          break
    
    ai = ai_move(current)
    current = current+ai
    print("ai selected " ,ai)
    print("AI current move is " ,current)


    
    if current >=20:
         print("ai wins")
         break

    
    
       
        
        
    



