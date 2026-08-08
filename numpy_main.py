import numpy as np
import matplotlib.pyplot as plt


def printHeader(title):

    print("\n" + "=" * 60)

    print(title)

    print("=" * 60)
    
    


a= np.array([1,2,3])
print(a)
print(type(a))
print('='*60)



b = np.array(
            [
                [
                    [9.0,8.0,7.0],
                
                    [6.0,5.0,4]
                ],

                [
                    [9.0,8.0,7.0],
                
                    [6.0,5.0,4]
                ]

            ]
        )
print(b)


print("Dimensions: ", b.ndim)
print("Shape     : ", b.shape)

printHeader("Printing Basic Values")

a = np.array(
                [   [  [ [1.0,1], [2,2] ],  [ [3,3], [4,4] ]  ],
    
                    [  [ [5,5], [6,6] ],  [ [7,7], [8,8] ]  ]  ], dtype='int64')
print(a)
print("Dimensions: ", a.ndim)
print("Shape     : ", a.shape)
print("DataType  :,", a.dtype)
print("ItemSize:", a.itemsize)
print("Size:",a.size)
print("Custom Item Size",a.itemsize * a.size)
print("Num of Bytes:", a.nbytes)

print('='*60)
a = np.array([1,2,3], dtype='int64')
print(a.itemsize)
print(a.itemsize * a.size)
print(a.nbytes)

a = np.array(
                [
                    [1, 2, 3,  4,  5,  6,  7],
                    [8, 9, 10, 11, 12, 13, 14]
                ]
            )
print('='*60)
print(a)
print(a[0,3])
print('='*60)
# Get a specific row. First value of first dimension and all values of second dimension
print(a[1, :]) 
# Get a specific column/ All values of first dimension and third value of second dimension
print(a[:, 2])
# Getting a little more fancy [startindex:endindex:stepsize]
print(a[0, 1:-1:2])
print(a[1,1:-1:1])
print(a[1,1:])
# 



printHeader("Getting elements from reverse side")
print(a[0])
print(a[0, -1:1:-2])
printHeader("Assign value 20 at second row index 5")
a[1,5] = 20
print(a)
a[:,2] = [1050,30]
#a[:,2] = 30 # Also, possible
#a[:,2] = [1050,30, 10] # Not possible from (3, ) to (2, )
print(a)
printHeader("3-Dimension Array")
b = np.array(
                [
                    [
                        [1,2],
                        [3,4]
                    ],
                    [
                        [5,6],
                        [7,8]
                    ]
                ]
            )
print(b)
print(b.shape)
print(b.nbytes)
print(b[0,1,1])
print(b[:,0,:])
printHeader("Replace")

b[:,0,:] = [90]
print(b)

printHeader("Replace 2 Values")
b = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print(b.ndim)
print(b.shape)
print(b[:,0,:])
b[:,0,:] = [22,55]
print(b)

printHeader("Initializing Different Types of Arrays")
z_mat= np.zeros((2,3))
print(z_mat)
print(z_mat.shape)
print(z_mat.ndim)

printHeader("All 1's Tensor")
a = np.ones((4,2,2), dtype='int64')
print(a.nbytes)
print(a)
printHeader("Any other number")
a= np.full((2,2), 99)
print(a)
#replace a values by 3
b=np.full_like(a,    3)
print(b)
print(b.shape)

printHeader("")
# Random decimal number
# Generates random numbers between 0 (inclusive) and 1 (exclusive) i.e. [0,1) 
z= np.random.rand()
print(z)
z=np.random.rand(4,2)
print(z)
z=np.random.randint(-4,8, size=(3,3))
print(z)
mean = 5.4 # mean
sigma = 0.5 # standard deviation
rand_norm = np.random.normal(mean, sigma, 1000000)
print(rand_norm)
printHeader("")

# plt.hist(rand_norm, bins=200)
# plt.show()
printHeader("")
z= np.identity(5, dtype='int8')
print(z)
printHeader("")

arr = np.array([[1,2,3], 
                [4,5,6]])
r1 = np.repeat(arr,2, axis=0)
print(r1)
output = np.ones((5,5))
print(output)
z = np.zeros((3,3))
print(z)
z[1,1] = 9
print(z)
printHeader("Range")

x_range = range(3,6,2)
print(x_range.start)
print(x_range.stop)
print(x_range.step)
printHeader("Numpy arrange")
arr = np.arange(1.0,10.0,0.5)
print(arr)
printHeader("Numpy linspace")

arr = np.linspace(0, 1, 4) # Start=0 (float), Stop=1 (float), Number of values=5 (int)
print(arr)

arr = np.logspace(-2, 2, 5) # Start=-2 (float), Stop=2 (float), Number of values=5 (int)
print(arr)

print(" ", end="")
for i in range(len(arr)):
    print(arr[i], end=",   ")
    
printHeader("Linear Algebra")

a = np.array([1,2,3,4])
print(a+2)
print(a-2)
print(a*2)
print(a/2)
print(a*a)

b = np.array([1,0,1,0])

print(a+b)

print(a**2)

