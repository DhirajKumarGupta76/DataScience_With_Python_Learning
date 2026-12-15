
# ==========================================================
# PYTHON FILE HANDLING - COMPLETE READ OPERATIONS
# ==========================================================

# File path
path = r"D:\B Tech\DS With Python\PYTHON\Learning\FileHandling\student.txt"


# ----------------------------------------------------------
# 1. OPEN AND READ FILE
# ----------------------------------------------------------

print("1. OPEN AND READ FILE")

try:
    file = open(path, "r")

    print(file.read())

    file.close()

    print("File closed successfully.")

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 2. READ ENTIRE FILE
# ----------------------------------------------------------

print("2. READ ENTIRE FILE")

try:
    with open(path, "r") as file:

        content = file.read()

        print(content)

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 3. READ FIRST N CHARACTERS
# ----------------------------------------------------------

print("3. READ FIRST 10 CHARACTERS")

try:
    with open(path, "r") as file:

        print(file.read(10))

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 4. READ ONE LINE
# ----------------------------------------------------------

print("4. READ ONE LINE")

try:
    with open(path, "r") as file:

        print(file.readline(), end="")

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 5. READ MULTIPLE LINES
# ----------------------------------------------------------

print("5. READ TWO LINES")

try:
    with open(path, "r") as file:

        print(file.readline(), end="")
        print(file.readline(), end="")

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 6. READ ALL LINES INTO A LIST
# ----------------------------------------------------------

print("6. READLINES()")

try:
    with open(path, "r") as file:

        lines = file.readlines()

        print(lines)

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 7. READ USING FOR LOOP
# ----------------------------------------------------------

print("7. READ USING FOR LOOP")

try:
    with open(path, "r") as file:

        for line in file:
            print(line, end="")

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 8. USING WITH OPEN (BEST METHOD)
# ----------------------------------------------------------

print("8. WITH OPEN")

try:
    with open(path, "r") as file:

        print(file.read())

    print("File automatically closed:", file.closed)

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 9. READ CHARACTER BY CHARACTER
# ----------------------------------------------------------

print("9. CHARACTER BY CHARACTER")

try:
    with open(path, "r") as file:

        while True:

            ch = file.read(1)

            if ch == "":
                break

            print(ch, end=" ")

    print()

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 10. READ LINE BY LINE USING WHILE
# ----------------------------------------------------------

print("10. READ LINE BY LINE")

try:
    with open(path, "r") as file:

        while True:

            line = file.readline()

            if line == "":
                break

            print(line, end="")

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 11. FILE POINTER (TELL)
# ----------------------------------------------------------

print("11. FILE POINTER - TELL()")

try:
    with open(path, "r") as file:

        print("Content:", file.read(5))

        print("Pointer Position:", file.tell())

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 12. MOVE FILE POINTER (SEEK)
# ----------------------------------------------------------

print("12. SEEK()")

try:
    with open(path, "r") as file:

        file.seek(0)

        print(file.read())

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 13. FILE INFORMATION
# ----------------------------------------------------------

print("13. FILE INFORMATION")

try:
    with open(path, "r") as file:

        print("File Name :", file.name)
        print("Mode      :", file.mode)
        print("Readable  :", file.readable())
        print("Writable  :", file.writable())
        print("Closed    :", file.closed)

    print("After Closing:", file.closed)

except FileNotFoundError:
    print("File not found!")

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

except PermissionError:
    print("Permission denied.")

except OSError as error:
    print("File error:", error)

print("\n------------------------------------------")


# ----------------------------------------------------------
# 15. READ BINARY FILE
# ----------------------------------------------------------

print("15. READ BINARY FILE")

try:
    with open("image.jpg", "rb") as file:

        data = file.read(20)

        print(data)

except FileNotFoundError:
    print("image.jpg not found.")

except OSError as error:
    print("File error:", error)

print("\n------------------------------------------")


# ----------------------------------------------------------
# 16. READ CSV FILE
# ----------------------------------------------------------

print("16. READ CSV FILE")

try:
    with open("marks.csv", "r", encoding="utf-8") as file:

        for line in file:

            print(line.strip())

except FileNotFoundError:
    print("marks.csv not found.")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 17. POINTER MOVEMENT
# ----------------------------------------------------------

print("17. POINTER MOVEMENT")

try:
    with open(path, "r") as file:

        print("First 5 characters:", file.read(5))

        print("Pointer:", file.tell())

        print("Next 5 characters:", file.read(5))

        print("Pointer:", file.tell())

        file.seek(0)

        print("After seek(0):")

        print(file.read(5))

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 18. ADDITIONAL READING METHODS
# ----------------------------------------------------------

print("18. ADDITIONAL READING METHODS")

try:
    with open(path, "r") as file:

        print("read(0):", repr(file.read(0)))

        file.seek(0)

        print("readline(3):", repr(file.readline(3)))

        file.seek(0)

        line = file.readline()

        print("strip():", repr(line.strip()))

        print("rstrip():", repr(line.rstrip()))

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 19. FILE CLOSED CHECK
# ----------------------------------------------------------

print("19. FILE CLOSED CHECK")

try:
    file = open(path, "r")

    print("Before closing:", file.closed)

    file.close()

    print("After closing:", file.closed)

except FileNotFoundError:
    print("File not found!")

print("\n------------------------------------------")


# ----------------------------------------------------------
# 20. SUMMARY OF FILE HANDLING METHODS
# ----------------------------------------------------------

print("20. COMMON FILE METHODS")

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
