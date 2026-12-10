# # password=input("Enter your password:")
# # if password  == "python123":
# #     print("Welcome")
# # else:
# #     print("Error")

# # answer=input("enter your answer(YES/NO):")
# # sun=answer=="no"
# # if not sun:
# #     print("Go gor walk")
# # else:
# #     # print("stay at home")

# exam=input("Enter your paper(python/java):")
# paper=exam=="python"
# if paper:
#     print("its on monday")
# else:
#     print("its on tuesday")    


marks=int(input("enter your marks: "))
if marks > 100 or marks <=0:
    print("Invalid")
elif marks > 90 and marks < 100:
    print("Got grade 'A'")    
elif marks > 80 and marks < 90:
    print("Got grade 'B'")
else :
    print("Got grade 'C")        
