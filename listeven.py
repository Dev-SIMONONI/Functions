def listeven (nums):
     even = 0
     odd = 0
     for num in nums:
          if num % 2 == 0:
               even+=1
          else:
               odd+=1
     print(f"there are {even} even numbers in {nums}")    
listeven([1,2,3,4,6])
