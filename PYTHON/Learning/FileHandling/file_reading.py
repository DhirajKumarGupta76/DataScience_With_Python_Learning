# ==========================================================
#            FILE READING IN PYTHON - COMPLETE GUIDE
# ==========================================================

# ----------------------------------------------------------
# 1. OPEN A FILE
# ----------------------------------------------------------

print("1. OPENING A FILE")

file = open("student.txt", "r")
print("File Opened Successfully")
file.close()

print("\n------------------------------------------")


# ----------------------------------------------------------
# 2. READ ENTIRE FILE
# ----------------------------------------------------------

print("2. READ ENTIRE FILE")

file = open("student.txt", "r")

content = file.read()

print(content)

file.close()

print("\n------------------------------------------")


# ----------------------------------------------------------
# 3. READ FIRST N CHARACTERS
# ----------------------------------------------------------

print("3. READ FIRST 10 CHARACTERS")

file = open("student.txt", "r")

print(file.read(10))

file.close()

print("\n------------------------------------------")


# ----------------------------------------------------------
# 4. READ ONE LINE
# ----------------------------------------------------------

print("4. READ ONE LINE")

file = open("student.txt", "r")

print(file.readline())

file.close()

print("\n------------------------------------------")


# ----------------------------------------------------------
# 5. READ MULTIPLE LINES
# ----------------------------------------------------------

print("5. READ TWO LINES")

file = open("student.txt", "r")

print(file.readline(), end="")
print(file.readline(), end="")

file.close()

print("\n------------------------------------------")


# ----------------------------------------------------------
# 6. READ ALL LINES INTO A LIST
# ----------------------------------------------------------

print("6. READLINES()")

file = open("student.txt", "r")

lines = file.readlines()

print(lines)

file.close()

print("\n------------------------------------------")


# ----------------------------------------------------------
# 7. READ USING FOR LOOP
# ----------------------------------------------------------

print("7. FOR LOOP")

file = open("student.txt", "r")

for line in file:
    print(line, end="")

file.close()

print("\n------------------------------------------")


# ----------------------------------------------------------
# 8. USING WITH OPEN (BEST METHOD)
# ----------------------------------------------------------

print("8. WITH OPEN")

with open("student.txt", "r") as file:
    print(file.read())

print("\n------------------------------------------")


# ----------------------------------------------------------
# 9. READ CHARACTER BY CHARACTER
# ----------------------------------------------------------

print("9. CHARACTER BY CHARACTER")

with open("student.txt", "r") as file:

    while True:

        ch = file.read(1)

        if ch == "":
            break

        print(ch, end=" ")

print()

print("\n------------------------------------------")


# ----------------------------------------------------------
# 10. READ LINE BY LINE USING WHILE
# ----------------------------------------------------------

print("10. LINE BY LINE")

with open("student.txt", "r") as file:

    while True:

        line = file.readline()

        if line == "":
            break

        print(line, end="")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 11. FILE POINTER (tell)
# ----------------------------------------------------------

print("11. FILE POINTER")

with open("student.txt", "r") as file:

    print(file.read(5))

    print("Pointer Position:", file.tell())

print("\n------------------------------------------")


# ----------------------------------------------------------
# 12. MOVE POINTER (seek)
# ----------------------------------------------------------

print("12. SEEK")

with open("student.txt", "r") as file:

    file.seek(6)

    print(file.read())

print("\n------------------------------------------")


# ----------------------------------------------------------
# 13. FILE INFORMATION
# ----------------------------------------------------------

print("13. FILE INFORMATION")

with open("student.txt", "r") as file:

    print("File Name :", file.name)
    print("Mode      :", file.mode)
    print("Readable  :", file.readable())
    print("Writable  :", file.writable())
    print("Closed    :", file.closed)

print("After Closing :", file.closed)

print("\n------------------------------------------")


# ----------------------------------------------------------
# 14. EXCEPTION HANDLING
# ----------------------------------------------------------

print("14. FILE NOT FOUND")

try:

    with open("abc.txt", "r") as file:

        print(file.read())

except FileNotFoundError:

    print("File does not exist.")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 15. READ BINARY FILE
# ----------------------------------------------------------

print("15. BINARY FILE")

try:

    with open("image.jpg", "rb") as file:

        data = file.read(20)

        print(data)

except FileNotFoundError:

    print("image.jpg not found")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 16. READ CSV FILE
# ----------------------------------------------------------

print("16. CSV FILE")

try:

    with open("marks.csv", "r") as file:

        for line in file:

            print(line.strip())

except FileNotFoundError:

    print("marks.csv not found")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 17. POINTER EXAMPLE
# ----------------------------------------------------------

print("17. POINTER MOVEMENT")

with open("student.txt", "r") as file:

    print(file.read(5))

    print("Pointer =", file.tell())

    print(file.read(5))

    print("Pointer =", file.tell())

    file.seek(0)

    print("After seek()")

    print(file.read(5))

print("\n------------------------------------------")


# ----------------------------------------------------------
# 18. SUMMARY OF METHODS
# ----------------------------------------------------------

print("18. COMMON METHODS")

print("""
open(filename, mode)
read()
read(size)
readline()
readlines()
close()
tell()
seek(position)
readable()
writable()
flush()
""")

print("------------------------------------------")

print("PROGRAM COMPLETED SUCCESSFULLY")