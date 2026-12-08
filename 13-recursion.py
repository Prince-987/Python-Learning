# def show(n):
#     if(n==0):
#         return      [RECURSIVE FUN.. THAT CALL ITSELF FIRST N AND THEN N-1]
#     print(n)
#     show(n-1)
# show(5)    
# def data(lst,i=0):
#     if i==len(lst):
#         print(" not found")
#         return
#     if lst[i]==3:
#         print("found",i)
#         return
#     data(lst,i+1)
# data([1,3,4,5,8])
def calc_sum(n):
    if (n==0):
        return 0
    return  calc_sum(n-1)+ n
   
sum=calc_sum(5)
print(sum)
# def dataa(lst,idx=0):
#     if(idx==len(lst)):
#         return
#     print(lst[idx])
#     dataa(lst,idx+1)
# lot=[1,2,4,6,9]
# dataa(lot)
 
    
    