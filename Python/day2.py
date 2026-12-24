"""
Tokens ----> Tokens are the building blocks for a Script..
Keywords, Literals, Identifiers, Punctuators, Variables, Operators..

Keywords--> Keywords are the reserved words in Python
There are 35 Keywords in Python, which have their own meaning..
Such as if,else,while,try,true etc...
All keywords are lowercase except True,False and None..

Variables--->It is a storage placeholder. It is a named memory location which holds the value..
We can even use Underscore as a Variable, we can start with uppercase and lowercase,
but we can't start with a numbers,symbols we also cannot have spaces in between..


name="siri"
place="vizag"
batch="PFS-VSP-010"
age=21
print(name)
print(age)
print(place)
print(batch)
#print(siri #it raises the syntax error as we didn't close the brace (syntax error)
#print(deepu) #it raises the name error
#print(Batch) name error as we have given caps----> Python is a case sensitive

#1batch='pfs' you cannot use numbers
#^batch="pfs" syntax error

email_id="sirishasirid2003@gmail.com"      #we use underscores to combine multiple words
print(email_id)

_=10   #underscore as a temp variable
print(_)

#True=45   #cannot use keywords as variable names
#print("True")

true=45
print(true)

#Multiassignment of variables
a=10
a,b=18,"siri"
print(a,b)
#a,=19."deepu",45  #ValueError
a,b=b,a; print(a,b)

a,b,c,d=10,2,'siri',True
print(d)
#a,b,c,d=10,2,'siri',true   --- name error
#print(d)
"""

a,b,c="tarun",23,9
print(a,b,c)



#Idnetifiers----> Names given to variables,functions,classes,modules....
#they also follow the rules of variables...

