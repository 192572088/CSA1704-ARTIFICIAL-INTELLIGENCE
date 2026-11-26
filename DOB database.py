
db = {
    "Ravi": "2002-05-10",
    "Anu": "2003-08-15",
    "Kumar": "2001-12-20"
}

name = input("Enter name: ")

if name in db:
    print("DOB:", db[name])
else:
    print("Name not found")
