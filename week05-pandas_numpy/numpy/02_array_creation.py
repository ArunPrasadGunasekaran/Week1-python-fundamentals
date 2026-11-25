import numpy as np
response_times=np.array([120, 250, 180, 90, 300])
weekly_requests=np.array([
    [100, 120, 140],
    [200, 220, 240]
])
prices=np.array([99.5, 149.99, 250.0])
print(response_times)
print(weekly_requests)
print(prices)
print(prices.dtype)

#exercise-2
print(weekly_requests.ndim)
print(weekly_requests.shape)
print(weekly_requests.size)

#exe-3
api_metrics = np.array([
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]
])
arr = np.array([
    [[1, 2], [3, 4], [5, 6]],
    [[7, 8], [9, 10], [11, 12]]
])
print("we")
print(api_metrics.ndim)
print(api_metrics.shape)
print(api_metrics.size)

data = np.array([10, 20, 30, 40])
print(data.shape)
print(data.ndim)

print("shape")
print(arr.ndim)
print(arr.shape)
print(arr.size)

#service_counts
service_counts=np.zeros(5,dtype=int)
print(service_counts)
print(service_counts.dtype)
error_counts=np.zeros(3)
print(error_counts)
print(error_counts.dtype)

#one
active_services=np.ones(4,dtype=int)
availability_matrix=np.ones((3,2),dtype=int)
print(active_services)
print(f"type:{active_services.dtype}")
print(f"shape:{active_services.shape}")
print(availability_matrix)
print(f"type:{availability_matrix.dtype}")
print(f"shape:{availability_matrix.shape}")

#arange

#request_ids: values from 1 to 10, inclusive.
request_ids=np.arange(1,11)
print(request_ids)
#even_numbers: even numbers from 2 through 20, inclusive.
even_numbers=np.arange(2,21,2)
print(even_numbers)
#test_codes: values 100, 110, 120, 130, 140.
test_codes=np.arange(100,141,10)
print(test_codes)

print(request_ids.shape, request_ids.size)
print(even_numbers.shape, even_numbers.size)
print(test_codes.shape, test_codes.size)

#index
response_times = np.array([120, 250, 180, 90, 300])

#The first element.
print(f"first_element:{response_times[0]}")
#The fourth element.
print(f"fourth_element:{response_times[3]}")
#The last element using negative indexing.
print(f"last_element:{response_times[-1]}")
#The second-to-last element using negative indexing.
print(f"second-to-last:{response_times[-2]}")

#slice
response_times = np.array([120, 250, 180, 90, 300])
#Change the first element to 100.
response_times[0]=100
#Change the last element to 350 using negative indexing.
response_times[-1]=350
#Print the updated array.
print(response_times)
#Explain whether these changes create a new array or modify the existing array.


response_times_slice = np.array([120, 250, 180, 90, 300])

#Change the elements at indices 1 and 2 to 400 using slicing.
#Change the last two elements to 500 using negative slicing.
#Print the final array.
#Explain why both assignments modify the existing array.

response_times_slice[1:3]=400
response_times_slice[-2:]=500
print(response_times_slice)
#Explain why both assignments modify the existing array.
#because we are using the same variable while modifying and not saving it in separate

a = np.array([10, 20, 30])
b = a
a = a * 2
print(a)
print(b)
# because multiplication is done after assigning a = b.
#so be still holds the old array data not the new one

#boolean masking

#Create a Boolean mask for response times greater than or equal to 180.
#Print the Boolean mask.
#Use the mask to print only the matching response times.

response_times = np.array([120, 250, 180, 90, 300])
mask=response_times>=180
print(mask)
print(response_times[mask])

#ANDCondition

response_times = np.array([120, 250, 180, 90, 300])
mask_and=(response_times < 120) | (response_times > 250)
print(mask_and)
print(response_times[mask_and])

#vectorization
#1. Every response time increased by 10.
print(response_times+10)
#2. Every response time multiplied by 2.
print(response_times*2)
#3. Every response time divided by 10.
print(response_times/10)

#exercise-2

adjusted_time = response_times*1.10
print(adjusted_time)


#exercise-5
daily_requests = np.array([
    [100, 200, 300],
    [400, 500, 600]
])
service_limits = np.array([10, 20, 30])
result = daily_requests - service_limits
print(result)

#What is daily_requests.shape?
#(2,3)
#What is service_limits.shape?
#(3,)
#Are the arrays compatible for broadcasting?
#Yes
#What will result contain?
#[[ 90 180 270]
#[390 480 570]]

#What will result.shape be?
#(2,3)

A = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
B = np.array([[1], [2]])
c=A+B
print(c)


#What is B.shape?
#(2,1)
print(B.shape)
#Is A + B compatible with broadcasting?
#yes
#If compatible, what will the resulting array be?
#[[11 21 31]
#[42 52 62]]


A = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
B = np.array([1,2])

#What is B.shape?
#(,2)
#Is A + B compatible with broadcasting? Why or why not?
#No because B has only two element where as A has three element for each row
#If incompatible, what change to B's shape would make it compatible?
#B should also have three columns(or elements)
# Which means B's shape should be (,3)

A = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

B = np.array([[1], [2],[3]])

#What is B.shape?
#(3,1)
#Is A + B compatible with broadcasting?
#No
#Why?
# "B" has more rows than "A"


response_times = np.array([
    [120, 150, 180],
    [200, 220, 240]
])
print(np.sum(response_times))


#AXIS
response_times = np.array([
    [120, 150, 180],
    [200, 220, 240]
])

print(np.sum(response_times))
print(np.sum(response_times, axis=1))
print(np.sum(response_times, axis=0))

#mean
sales = np.array([
    [100, 200, 300],
    [150, 250, 350],
    [200, 300, 400]
])
print(np.sum(sales, axis=0))
print(np.mean(sales, axis=0))

response_times = np.array([
    [120, 150, 180],
    [200, 220, 240]
])
print(np.max(response_times, axis=1))
print(np.min(response_times, axis=0))
print(np.mean(response_times))

response_times = np.array([120, 250, 180, 90, 300, 450, 160])
#Your task:
#1. Create a Boolean mask to identify response times greater than 200.
mask=response_times >200

#2. Use that mask to retrieve only those response times.
masked=response_times[mask]
print(masked)
#3. Calculate the average of the filtered response times using np.mean().
avg_res_time=np.mean(masked)
print(avg_res_time)

response_times_2 = np.array([120, 250, 180, 90, 300, 450, 160])
#Write code to:
#1. Create a Boolean mask for response times >= 150 and <= 350.
masked_and=(response_times_2 >=150) & (response_times_2 <= 350)
print(masked_and)
#2. Retrieve the matching values.
print(response_times_2[masked_and])
#3. Calculate their maximum using np.max().
print(np.max(response_times_2[masked_and]))

#reshape
import numpy as np
daily_requests = np.array([100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200])

print("#Perform these tasks:")
#1. Print the original array's shape and size.
print(daily_requests.shape)
print(daily_requests.size)
#2. Reshape the array into 3 rows and 4 columns.
Reshape=daily_requests.reshape(3,4)
print(Reshape)
#3. Print the reshaped array's shape and size.
print(Reshape.shape)
print(Reshape.size)
#4. Try reshaping it into 2 rows and 5 columns. Observe what happens and explain why.
#Reshape_try=daily_requests.reshape(2,5)
print(daily_requests.reshape(3, 4))
print(daily_requests.reshape(4, 3))
print(daily_requests.reshape(6, 2))
ndim=daily_requests.reshape(2, 2, 3)
print(ndim)
print(ndim.ndim)

print(daily_requests.reshape(3, 2, 2))

print("flattern&raven")
import numpy as np

original = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

# Flatten
flat = original.flatten()
flat[0] = 999

print("Original after flatten modification:")
print(original)

# Ravel
rav = original.ravel()
rav[1] = 888

print("Original after ravel modification:")
print(original)

#transpose
data = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])

print(data.T)


matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print("#1)matrix.T.shape")
print(matrix.T.shape)
#2)matrix.T.T.shape
print(matrix.T.T.shape)
#3)Will matrix.T.T produce the original matrix?
yes

