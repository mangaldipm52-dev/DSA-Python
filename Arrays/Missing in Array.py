arr1 = [1,2,3,4,6,7,8]

small_num= min(arr1)
print(small_num)
big_num = max(arr1)
print(big_num)

""" at first  find most large number and the small number from the array
 in this arry 1 - 8 in 1 - 8, (2,3,4,5,6,7) has those numbers ,
  i check in the arry all number is present in the arry or not
   those number is not present write this number """

for i in range(small_num,big_num):
    if i not in arr1:
        print(i)



   

   