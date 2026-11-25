import numpy as np


#In a short comment, explain why the first multiplication and the second multiplication produce different results.

daily_requests = [100, 250, 180, 320, 150]
#Print the result of multiplying daily_requests by 2 as a Python list.

print(daily_requests*2)
#Import NumPy and convert daily_requests into a NumPy array.

daily_requests_np=np.array(daily_requests)
#Multiply the NumPy array by 2 and print the result.

multiplied_result=daily_requests_np*2
print(multiplied_result)

#Calculate the total number of requests using NumPy's sum() function and print it.
add_result=np.sum(daily_requests_np)
print(add_result)

#In a short comment, explain why the first multiplication and the second multiplication produce different results.
# with python array when we multiply by two its making the entire list double,
# but when it comes to numpy its taking each value from the list and performs the multiplication.