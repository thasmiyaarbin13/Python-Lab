#tuple operations
n=int(input("how many tuple elements?"))
values=tuple(int(input(f"enter element{i+1}:")) for i in range(n))
print("tuple  :",values)
print("maximum :",max(values))
print("minimum :",min(values))
item=int(input("enter an element to count:"))
print("count :",values.count(item))
item=int(input("enter an element to find index:"))
if item in values:
    print("index :",values.index(item))
else:
    print("element not found!")

#set operations
set1=set(map(int,input("enter set 1 integers:").split()))
set2=set(map(int,input("enter set 2 integers:").split()))
print("union  :",set1|set2)
print("intersection :",set1 and set2)
print("difference(s1-s2) :",set1-set2)
print("symmetric difference :",set1^set2)

#c.employee dictionary operation
employees={101:"asha",102:"ravi"}
emp_id=int(input("enter new employee id"))
employees[emp_id]=input("enter employee name:")
emp_id=int(input("enter employee id to update:"))
if emp_id in employees:
    employees[emp_id]=input("enter updated name:")
else:
    print("employee id not found")
emp_id=int(input("enter employee id to delete:"))
if emp_id in employees:
    del employees[emp_id]
else:
    print("not found")
emp_id=int(input("enter employee id to search:"))
if emp_id in employees:
    print("employee name:",employees [emp_id])
else:
    print("employee not found")
print("employee records:",employees)