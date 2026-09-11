# ============================================================
#         PYTHON STRING replace() METHOD - COMPLETE DEMO
# ============================================================
# replace() is used to replace one substring with another.
#
# Syntax:
# string.replace(old, new, count)
#
# old   -> substring to be replaced
# new   -> new substring
# count -> (optional) number of replacements
#
# NOTE:
# Strings are immutable.
# replace() returns a NEW string.
# ============================================================


# ------------------------------------------------------------
# Example 1 : Basic Replace
# ------------------------------------------------------------

text = "I love Python"

print("Original String :", text)

new_text = text.replace("Python", "Java")

print("After Replace   :", new_text)


# ------------------------------------------------------------
# Example 2 : Original String is NOT Changed
# ------------------------------------------------------------

print("\nExample 2")

text = "Python"

text.replace("Python", "Java")     # Not stored

print("Original :", text)

# Correct Way
text = text.replace("Python", "Java")

print("Updated  :", text)


# ------------------------------------------------------------
# Example 3 : Replace All Occurrences
# ------------------------------------------------------------

print("\nExample 3")

text = "apple apple apple"

print("Original :", text)

print("Replace All :", text.replace("apple", "mango"))


# ------------------------------------------------------------
# Example 4 : Replace Only First Occurrence
# ------------------------------------------------------------

print("\nExample 4")

text = "apple apple apple"

print(text.replace("apple", "mango", 1))


# ------------------------------------------------------------
# Example 5 : Replace First Two Occurrences
# ------------------------------------------------------------

print("\nExample 5")

text = "apple apple apple"

print(text.replace("apple", "mango", 2))


# ------------------------------------------------------------
# Example 6 : Replace Character
# ------------------------------------------------------------

print("\nExample 6")

text = "banana"

print("Original :", text)

print("Replace a with @ :", text.replace("a", "@"))


# ------------------------------------------------------------
# Example 7 : Remove Spaces
# ------------------------------------------------------------

print("\nExample 7")

text = "Python Programming Language"

print("Original :", text)

print("Without Spaces :", text.replace(" ", ""))


# ------------------------------------------------------------
# Example 8 : Replace Space with Dash
# ------------------------------------------------------------

print("\nExample 8")

text = "Python Programming"

print(text.replace(" ", "-"))


# ------------------------------------------------------------
# Example 9 : Replace Space with Underscore
# ------------------------------------------------------------

print("\nExample 9")

text = "Python Programming"

print(text.replace(" ", "_"))


# ------------------------------------------------------------
# Example 10 : Remove Comma
# ------------------------------------------------------------

print("\nExample 10")

number = "1,23,45,678"

print(number.replace(",", ""))


# ------------------------------------------------------------
# Example 11 : Replace Dot
# ------------------------------------------------------------

print("\nExample 11")

website = "www.google.com"

print(website.replace(".", "-"))


# ------------------------------------------------------------
# Example 12 : Replace Not Existing Word
# ------------------------------------------------------------

print("\nExample 12")

text = "Python"

print(text.replace("Java", "C++"))

# Since "Java" doesn't exist, nothing changes.


# ------------------------------------------------------------
# Example 13 : Replace Multiple Words
# ------------------------------------------------------------

print("\nExample 13")

sentence = "Python is easy and Python is powerful"

sentence = sentence.replace("Python", "Java")

print(sentence)


# ------------------------------------------------------------
# Example 14 : Replace Using Variables
# ------------------------------------------------------------

print("\nExample 14")

text = "I love Cricket"

old_word = "Cricket"
new_word = "Football"

print(text.replace(old_word, new_word))


# ------------------------------------------------------------
# Example 15 : Replace Only First Python
# ------------------------------------------------------------

print("\nExample 15")

text = "Python Python Python"

print(text.replace("Python", "Java", 1))


# ------------------------------------------------------------
# Example 16 : User Input
# ------------------------------------------------------------

print("\nExample 16")

sentence = input("Enter a sentence : ")

old = input("Enter word to replace : ")

new = input("Enter new word : ")

updated = sentence.replace(old, new)

print("Updated Sentence :", updated)


# ------------------------------------------------------------
# Example 17 : Remove Vowels
# ------------------------------------------------------------

print("\nExample 17")

text = "Programming"

text = text.replace("a", "")
text = text.replace("e", "")
text = text.replace("i", "")
text = text.replace("o", "")
text = text.replace("u", "")

print(text)


# ------------------------------------------------------------
# Example 18 : Convert Date Format
# ------------------------------------------------------------

print("\nExample 18")

date = "27-06-2026"

print(date.replace("-", "/"))


# ------------------------------------------------------------
# Example 19 : Replace Digits
# ------------------------------------------------------------

print("\nExample 19")

text = "Room Number 101"

print(text.replace("101", "202"))


# ------------------------------------------------------------
# Example 20 : Chaining replace()
# ------------------------------------------------------------

print("\nExample 20")

text = "Python Java C++"

text = text.replace("Python", "HTML")
text = text.replace("Java", "CSS")
text = text.replace("C++", "JavaScript")

print(text)


# ------------------------------------------------------------
# Example 21 : Case Sensitive
# ------------------------------------------------------------

print("\nExample 21")

text = "Python python PYTHON"

print(text.replace("python", "Java"))

# Only lowercase 'python' is replaced.


# ------------------------------------------------------------
# Example 22 : Replace Special Character
# ------------------------------------------------------------

print("\nExample 22")

email = "student@gmail.com"

print(email.replace("@", " at "))


# ------------------------------------------------------------
# Example 23 : Replace Newline
# ------------------------------------------------------------

print("\nExample 23")

text = "Python\nJava\nC++"

print(text.replace("\n", " | "))


# ------------------------------------------------------------
# Example 24 : Replace Tab
# ------------------------------------------------------------

print("\nExample 24")

text = "Python\tJava\tC++"

print(text.replace("\t", " -> "))


# ------------------------------------------------------------
# Example 25 : Final Summary
# ------------------------------------------------------------

print("\n========== SUMMARY ==========")

sample = "Python Programming"

print("Original              :", sample)
print("Replace Word          :", sample.replace("Python", "Java"))
print("Replace Character     :", sample.replace("a", "@"))
print("Remove Spaces         :", sample.replace(" ", ""))
print("Replace Spaces        :", sample.replace(" ", "_"))
print("Only First Replace    :", sample.replace("P", "X", 1))

print("\n===== End of replace() Demonstration =====")