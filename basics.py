
print("hello woeld")
a=5
b=int(input())
print(b)
print(type(a))
name="anju"
print(type(name))
c=7.5
print(type(c))

x=1
y=2.5
z="python"
x,y,z=1,2.5,"python"
print(x,y,z)


n = int(input("Enter a number: "))

while n != 1:
    print(n)

    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1

print(1)



def add(a,b):
    return a+b

sum=add(5,5)
print(sum)



def multiply(a,b):
    return a*b

product = multiply(5, 5)
print(product)


def substrack(a,b):
    return a//b
product = substrack(5,5)
print(product)

def userdefined function name();
def hello():
    print("Hello Anjana")


n = int(input("Enter a number: "))
temp = n
sum = 0

while n > 0:
    digit = n % 10
    fact = 1

    for i in range(1, digit + 1):
        fact = fact * i

    sum = sum + fact
    n = n // 10

if sum == temp:
    print("Strong Number")
else:
    print("Not a Strong Number")

a = [10,20,30]
print(type(2))
print(a[1])

nagative indexing
a = [10, 20, 30]
print(a[1])  # Output: 20

list slicing
a = [10,20,30,40]
print(a[1:4])


a = [1, 2]
a.append([3, 4])
print(a)

a = [10,20,30]
a.remove(10)
print(a)

a = [1, 2, 3, 4, 5,]
a.remove(2)
print(a)

a = [1, 2, 3, 4, 5,]
print(len(a))

# Student={
#     "name": "Anjana",
#     "age": 20,
# }
# print(Student["name"])


.
