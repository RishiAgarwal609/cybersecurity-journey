# Day 03 - Slicing tricks and string formatting

Date:2026-12-30  

## What I studied
Udemy: Learn Python Programming Masterclass, Section 3 (lectures 31 to 40)
- Advanced string slicing with negative numbers
- Step slicing
- Reversing strings with negative steps
- The slicing challenge and common slicing idioms
- String operators: concatenation, multiplication, `in`
- Replacement fields with `.format()`
- Advanced formatting: field width, alignment, precision
- f-strings (Python 3.6+)
- Python 2 style string interpolation (legacy)
- Recap of Python fundamentals

## What I learned

### Slicing with negative numbers
Negative positions count from the end of the string. The stop position is never included.
```python
s = "0123456789"
print(s[-4:-1])     # 678
print(s[-3:])       # 789
print(s[:-2])       # 01234567
```

### Step slicing: `[start:stop:step]`
```python
s = "0123456789"
print(s[::2])       # 02468   (every 2nd character)
print(s[::3])       # 0369
print(s[1:8:3])     # 147
```

### Reversing with a negative step
```python
s = "0123456789"
print(s[::-1])      # 9876543210
print(s[8:2:-2])    # 864   (going backwards, start must be bigger than stop)
```
`[::-1]` is the most common idiom for reversing a string.

### String operators
```python
print("ab" + "cd")        # abcd      (concatenation)
print("ab" * 3)           # ababab    (repetition)
print("a" in "cat")       # True      (membership)
print("z" not in "cat")   # True
```

### .format() and replacement fields
```python
print("{} scored {} points".format("Rishi", 90))
print("{1} comes after {0}".format("A", "B"))    # B comes after A
```

### Controlling width, alignment and precision
Format: `{:alignment width .precision type}`
```python
print("{:>10}|".format("Hi"))      # right-aligned in 10 spaces
print("{:<10}|".format("Hi"))      # left-aligned
print("{:^10}|".format("Hi"))      # centered
print("{:.2f}".format(3.14159))    # 3.14   (2 decimal places)
print("{:8.2f}".format(3.14159))   # width 8, 2 decimals
```
Numbers are right-aligned by default. Strings are left-aligned by default.

### f-strings (the modern way)
Put `f` before the string and write variables or expressions inside `{}`.
```python
name = "Rishi"
print(f"Hello, {name}")           # Hello, Rishi
print(f"6 times 7 is {6 * 7}")    # 6 times 7 is 42
print(f"{3.14159:.2f}")           # 3.14
```
f-strings are shorter and easier to read than `.format()`, so I will use them most of the time.

### Python 2 style formatting (legacy)
Older code uses `%`. I only need to recognise it.
```python
print("%s has %d points" % ("Rishi", 90))
print("%.2f" % 3.14159)
```

## Practice / code I tried
age = int(input("Age: "))
if age >= 18:
    print(f"Since You are above {age}, you are eligible to vote.")

else:
    print(f"Since You are under {age}, you are not eligible to vote.")


## What was hard or confusing
- Actually String Formatting was Confusing at first but with practise it was managaebale.

## In my own words
(Explain what `[::-1]` does and why you would pick an f-string over `.format()`, in 3 or 4 sentences.)
[::-1] - It prints the whole string backwards from ending to starting without leaving any character.
I would pick f-string over .format() because it is easy and have very less chances to make mistakes.

## Tomorrow
- Start the next section of the course

Time spent: X hours
