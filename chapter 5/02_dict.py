marks={
    "harry":90,
    "harsh":100,
    "darshan":20
}

#print(marks.items())
#print(marks.values())
marks.update({"harry":99})
print(marks)

print(marks.get("harry"))#prints none
print(marks["harry"])#returns error

print(marks.get("harry2")) #prints non no error