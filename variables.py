Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
print(3+5)
8
a=10
print(a)
10
b=20
print(b)
20
x=40
print(x)
40
z=50
print(z)
50
a3=80
print(a3)
80
b123456789=300
print(b123456789)
300
6a=90
SyntaxError: invalid decimal literal
3=80
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
@=90
SyntaxError: invalid syntax
_=90
print(_)
90
a=4,a=5
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
a=4;b=5
print(a+b)
9
print(a,b)
4 5
a,b=3,4
print(a,b)
3 4
a=2,3,4
print(a)
(2, 3, 4)
a=b=c=10
print(a,b,c)
10 10 10
a,b,c=(2,3,4)
print(a,b,c)
2 3 4
a,b,c=2,3,4,5,6,7
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    a,b,c=2,3,4,5,6,7
ValueError: too many values to unpack (expected 3, got 6)
first name="likitha"
SyntaxError: invalid syntax
first_name="likitha"
print(first_name)
likitha
>>> last_name="annabathuni"
>>> print(last_name)
annabathuni
>>> fname="likitha"
>>> print(fname)
likitha
>>> lname="annabathuni"
>>> print(lname)
annabathuni
>>> firstname="likitha"
>>> print(fname+lname)
likithaannabathuni
>>> print(fname,lname)
likitha annabathuni
>>> print(fname+" "+lname)
likitha annabathuni
>>> name="likitha"
>>> print(name)
likitha
>>> print("name")
name
>>> city="guntur"
>>> print(city)
guntur
>>> NAME="likitha"
>>> print(NAME)
likitha
>>> Name="likitha"
>>> print(Name)
likitha
>>> a=5
>>> print(a)
5
>>> del a
>>> print(a)
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a3'?
