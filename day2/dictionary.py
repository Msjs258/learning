#字典
students={"Hermione":"Gryffindor",
          "Harry":"Gryffindor",
          "Ron":"Gryffindor",
          "Draco":"Slytherin"}

print(students["Draco"])

for student in students:
    print(student,students[student],sep=',')


#字典数组
stus = [
    {"name":"Hermione","house":"Gryffindor","patrons":"Otter"},
    {"name":"Harry","house":"Gryffindor","patrons":"Sci"},
    {"name":"Ron","house":"Gryffindor","patrons":"Dre"},
    {"name":"Draco","house":"Beijin","patrons":"None"}
]

for student in stus:
    print(student["name"],student["house"],student["patrons"],sep="   ")










