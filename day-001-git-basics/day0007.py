import random
secret=random.randint(1,100)
tries=0
while True:
    num=input("Enter your number (1,100) :")
    if not num.isdigit():
      print("Please type a number")
      continue 
    guess=int(num)
    tries+=1
    if guess > secret :
      print("To high ")
    elif guess < secret:
      print("to low")
    else:
      print(f"Coreect! You got it {tries} tries")
      break      
