# Python Assignment 1: Data Structures - Strings & Tuples
# Name: Ishaan

# ---------- 1. String concatenation ----------
greeting = "Hello"
name = input("Enter your Name :")
full_greeting = f"{greeting} {name}"
print(full_greeting)

welcome_text = "Welcome to Python programming"
message = f"{full_greeting},{welcome_text}"
print(message)

# ---------- 2. String slicing and indexing ----------
print(message[0])       # first character
print(message[-1])      # last character
print(message[:5])      # first 5 characters
print(message[-11:])    # last 11 characters
print(message[::-1])    # reversed string

word = "Python"
start = message.find(word)
print(start)                              # position of the word
print(message[start:start + len(word)])   # slice out the word

# ---------- 3. String methods ----------
text = "Python beginner tutorial"
print(text)
print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.count("t"))
print(text.replace("Python", "Machine Learning"))

# ---------- Tuples ----------
first_tuple = (10, 20, 30)
second_tuple = (40, 50, 60)
print(first_tuple, second_tuple)

t_combine = first_tuple + second_tuple
print(t_combine)
print(t_combine * 3)
print("Third element:", t_combine[2])
print("First three elements:", t_combine[:3])
print("Last three elements:", t_combine[-3:])
