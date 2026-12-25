"""
#Literals ----> These are the constants assigned to a variables
name="deepu"
age=24
salary=25000
validation= True
print(salary)
print(type(name))
print(name)
print(type(validation))


#Punctuators ---> They help us in storing data ---> [],(),{}
#[] ---> Lists,()----> Tuples, {} ---> dictionaries and sets

#Operators ---> Operators perform operations over operands
# +, -, *, /, **, %, //

price=1250
discount=0.10
tax=0.05
bill=(price-(price*discount))
final_bill= bill+(bill*tax)
print(final_bill)

#Datatypes---> Built-in datatypes----> numeric datatypes, boolean datatype
#none types, Sequences (Collections)---> strings,lists,tuples,sets,dictionaries
#(Mapping)

#Python by default allows type (Implicit)

#Numeric----> int,float,complex
#integer----> fixed quantities 0-9---->base10

age=21
print(age)
print(type(age))

#float----> discount,price,measurements,temp,pressure,power,voltage,humidity
discount=0.5
temperature=35.2
pressure=10.8
rainfall=13.5
print(rainfall)
print(type(rainfall))

#complex---> real and imaginary

i4=23
data=2+i4     #to avoid name error
print(data)   #i is not needed we use j

data=2+3j
print(data)
print(type(data))

#Boolean----> Validations True/False
valid= True
print(valid)
print(type(valid))


#Typecasting---> Converting to one type to another
#int--->float,bool,complex
#Every built-in datatype is a built-in function..
age=9
b=float(age)
print(b)
print(type(b))
c=float()
print(c)
d=complex(age)    #converting to complex type...
print(d)
e=bool(age)   #bool(anything)--->True,bool(nothing)--->False
print(e)
print(type(e))

"""
#float----> int,bool,complex
Price=21.9
b=int(Price)
print(b)
c=bool(Price)
print(c)
d=complex(Price)
print(d)

#bool----> int,float,complex
Female=True
b=int(Female)
print(b)
c=float(Female)
print(c)
d=complex(Female)
print(d)

#complex----> int,float,bool
a=3+4j
print(int(a.real))
b=4+5j
print(float(b.real))
c=6+5j
print(bool(c))


























