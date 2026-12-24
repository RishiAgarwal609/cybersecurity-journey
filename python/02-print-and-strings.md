# Print, Strings and Escape Characters

Source: Udemy Python Masterclass, Section 3 (in progress)

## 1. The print function
`print()` shows output on the screen.
```python
print("Hello, World!")
print(6 * 7)        # prints 42, Python can calculate
```
- Text goes inside quotes. Numbers and calculations do not need quotes.

## 2. Strings
A string is text inside quotes.
```python
name = "Rishi"
```

### Quotes
You can use single, double, or triple quotes.
```python
print('single quotes')
print("double quotes")
print("""triple quotes
can span many lines""")
```
Use double quotes outside if the text contains an apostrophe: `"it's fine"`.

### Concatenation (joining strings)
```python
print("Hello, " + "world")
```
`+` joins strings. It cannot join a string with a number directly.

### Input
`input()` asks the user to type something and returns it as a string.
```python
name = input("What is your name? ")
print("Hello, " + name)
```

## 3. Escape characters
A backslash `\` gives a character a special meaning inside a string.

| Code | Meaning |
|---|---|
| `\n` | new line |
| `\t` | tab (aligns text) |
| `\"` | a double quote inside a string |
| `\'` | a single quote inside a string |
| `\\` | a backslash |

```python
print("Name:\tRishi")
print("Line 1\nLine 2")
print("She said \"hi\"")
```

## Coding exercises done
- Displayed the string "My Hovercraft is Full of Eels"
- Printed the result of 6 times 7
- Formatted output using tabs

## Mistakes I made and fixed
- (add one honest mistake and how you fixed it)

## In my own words
(Explain strings and escape characters in 3-4 sentences, without looking at the notes.)
