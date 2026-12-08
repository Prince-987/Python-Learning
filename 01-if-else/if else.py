# age=int(input("age:")) 
# if(age>18):
#     print("you can vote")
# elif(age<18):
#         print("you cannot vote")
# else:
#             print("you vote at 1 poll")
A=int(input("A:"))
G=input("M/F:")
if((A==1 or A==2 )and G=="M"):
    print("fee us 500")
elif((A==3 or A==4)or G=="M"):
    print("fee is 800")
elif(A==5 and G=="M"):
     print("fee is 300")
else:
     print("no fee")
     