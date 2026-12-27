python = {"Anjan", "Rahul", "Siddu", "John", "Roman"}
java = {"Anjan", "Roman", "John", "Batista"}
sql = {"Anjan", "Siddu", "Roman", "Rock"}
"""1. Find students enrolled in all three courses.
2. Find students enrolled only in Python.
3. Find students enrolled in Python and Java but NOT SQL.
4. Find students enrolled in exactly two courses.
5. Find the total number of unique students."""
a=set()
b=set()
c=set()
for i in python:
    if i in java and i  in  python:
        a.add(i)
    if i not in java and i not in sql:
        b.add(i)
    if i in java and i not in sql:
        c.add(i)
print(a)
print(b)
print(c)
f=set(c)
f=python.union(java)
ci=set()
ci=f.union(sql)
print(ci)
hi=set()
for i in python:
    if i in java and  i not in sql:
            hi.add(i)
    if i in sql and i not in java:
        hi.add(i)
for i in java:
    if i in python and i not in sql:
        hi.add(i)
    if i in sql and i not in python:
        hi.add(i)
print(hi) 
