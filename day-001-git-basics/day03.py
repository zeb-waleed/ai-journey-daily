# # # name="waleed   zeb"
# # # clean=name.capitalize()
# # # print(clean)
# # # print(name[:4])
# # # print(name[-1])
# # # print(name[::-1])

# # # joined="".join(name)
# # # print(joined)
# # # final=joined.capitalize()
# # # print(final)
# # name="  waleeed    zeb  "
# # print(f" Raw spaces [{name}]")
# # clean=name.strip()
# # print(f"[{clean}]")
# # Enter your full name:    aLI     haSSan
# # ------------------------------
# # Name     : Ali Hassan
# # Initials : A.H.
# # Username : ali_has
# # Letters  : 9
# # ------------------------------
# name=input("enter your name: ")
# word=name.split()
# full_name=" ".join(word).title()
# first=word[0]
# last=word[-1]
# initials=f"{first[0]}.{last[-1]}".upper()
# username=f"{first}_{last[:3]}".lower()
# letters=len(first) + len(last)
# print("-" *30)
# print(f"full_name {full_name}")
# print(f"Name :{initials}")
# print(f"username {username}")
# print(f"letters {letters}")
# print("-"*30)
name="waleed"
print(name[::2])