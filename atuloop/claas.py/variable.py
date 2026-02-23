'''
 variables types in python 
=>It is like a container which may or may not store some data 
=> it is named  memory location

=>types of variables in python
3 type of varible in oop 
1.intstance variable 
2.class variable 
3.local variable

1.intstance variable =>
=> the variables which are written with self keyword is called instance var.
=> individual copy is created for every ibject
=> the variables are intialixed by using constructor(__init__)
=>those are access using self and ref var
                   
                   class student:
                       def__init__(self,r,n,m):
                           self.roll=r
                           self.name=n
                           self.marks=m
                           
                
                
                
2.class variable(static):>
=> class variable are the variables which are created outside constuctor and 
inside class body.
=>single copy is created and shared among all object 
=>We can change and update class variable and update value 
shared all object.
=> class variable accessed via reference variable
as well as class name.

3)local variable=>
local variable are the variable are store rhe value 
temporary

Q) what is methods 
A method is like a function, but it belongs to an object.

Example: "hello".upper() → here .upper() is a method of the
string object "hello" that makes it uppercase.
Q)what is types of method

In Python, inside a class, methods are usually of 3 main types:

Instance Methods

Work with an object (instance) of a class.

Can use and change object data.

Example:

class Dog:
    def bark(self):  # instance method
        print("Woof!")


Class Methods

Work with the class itself, not just objects.

Defined with @classmethod.

Example:

class Dog:
    count = 0
    @classmethod
    def show_count(cls):  # class method
        print("Total dogs:", cls.count)


Static Methods

Don’t depend on class or object data.

Like a normal function inside a class.

Defined with @staticmethod.

Example:

class Math:
    @staticmethod
    def add(x, y):  # static method
        return x + y
Q)why to use methods
To organize code better inside classes.

To reuse code instead of writing the same logic again.

To make code easier to understand (methods describe what objects can do).

Example: A Car class with methods like start(), stop(), drive() is easier
to understand than writing random functions everywhere.



homewok
player has jersey no,name,runs, wikets and team name.
create getters and setter for all 

to create your own a decorator for function /
? what os decorator

create one class of your choice with minjimun 3 attributes . 
2 are instance and 1 class vatiable
'''