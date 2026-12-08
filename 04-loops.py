# count=1                     #loops conditions
# while count<=101:
#     print(count)
#     count+=1
# i=100
# while i>=1:
#     print(i)
#    # i-=1
# i=1
# while i<=10:
#     print(n*i)
#     i+=1
# nums=[1,4,9,16,25,36,49,64,81,100]
# idx=0
# while  idx<=len(nums)-1:
#     print(nums[idx])
#     idx+=1
# nums=(1,4,9,16,25,49,64,81,100)
# target=int(input("enter target:"))
# idx=0
# while idx<len(nums):
#     if(target==nums[idx]):
#         print(" target found at ",idx)
#         break
#     idx+=1
                                            #USE OF BREAK TO TERMINATE FROM LOOP
# i=1
# while i<=5:
#     print(i)
#     if(i==3):   # print no.at 3 
#         break
#     i+=1                              
                                       # use of continue to skip the step
i=0
# while i<=10:
#     if(i%2==0):         #  continue statement skip even no. 
#         i+=1
#         continue
#     print(i)
#     i+=1
                                     
                      # USING OF FOR LOOP
# list=[1,2,3,4,5]
# for el in list:           
#     # if(el==3):                     sequencially  element
#         print("found",) 
list=[1,4,9,16,25,49,64,81,100]
idx=0
x=49
for el in list:                      # linear search 
    if(el==x):
        print("found",idx)
    idx +=1
       

              