# Day 02 - Variables, numbers and string slicing

Date: 2026-12-27  (replace with the real date)

## What I studied
Udemy: Learn Python Programming Masterclass, Section 3 (lectures 21 to 30)
- Advanced string manipulation: backslashes and special characters
- Variables and data types (int, string and more)
- Strong typing and data type compatibility
- Numeric data types: int, float, complex
- Numeric operators and calculations
- Expressions
- Coding Exercise 4: integer division
- Operator precedence
- The str type: a sequence of characters
- Negative indexing
- String slicing

## What I learned

### Variables and data types
A variable stores a value. Python works out the type from the value.
```python
age = 16            # int
price = 9.99        # float
name = "Rishi"      # str
z = 3 + 2j          # complex
print(type(age))    # <class 'int'>
```

### Strong typing
Python won't silently mix incompatible types.
```python
print("5" + 3)          # TypeError
print("5" + str(3))     # "53"  (convert first)
print(int("5") + 3)     # 8
```

### Numeric operators
| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` `-` `*` | add, subtract, multiply | `6 * 7` | 42 |
| `/` | division (always a float) | `7 / 2` | 3.5 |
| `//` | integer (floor) division | `7 // 2` | 3 |
| `%` | remainder | `7 % 2` | 1 |
| `**` | power | `2 ** 3` | 8 |

### Expressions
An expression is anything Python can calculate into a value, like `3 + 4 * 2`.

### Operator precedence
Order of operations, highest first: brackets `()`, then `**`, then `* / // %`, then `+ -`.
```python
print(2 + 3 * 4)      # 14
print((2 + 3) * 4)    # 20
```

### Strings are sequences
Every character in a string has a position (index), starting from 0.
```python
word = "Python"
print(word[0])      # P
print(word[-1])     # n   (negative index counts from the end)
print(word[-2])     # o
```

### String slicing: `string[start:stop:step]`
The stop position is not included.
```python
word = "Python"
print(word[0:3])    # Pyt
print(word[2:])     # thon
print(word[:4])     # Pyth
print(word[::2])    # Pto  (every second character)
print(word[::-1])   # nohtyP  (reversed)
```

## Practice / code I tried
```python
print(17 // 5)          # whole number result
print(17 % 5)           # remainder
print("Hello"[1:4])     # ell
```
a = 24
b = 6

print(a + b)     #9
print(a - b)     #-3
print(a * b)     #18    
print(a / b)     #0.5 Gives Float Type
print(a // b)    #0
print(a % b)     #3
print(a ** b)    #729
print()
for i in range(1, a // b):
    print(i) 

## What was hard or confusing
- Some Arithmetic Operators were confusing like // and % and ** 


## Tomorrow
- Continue Section 3 (lecture 31 onward)

Time spent: 1.4 hours
