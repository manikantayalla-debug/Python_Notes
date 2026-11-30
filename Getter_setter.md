# Getters and Setters in Python

## 1. Why do we need Getters and Setters?

Consider a class `Student` that stores the marks of a student.

```python
class Student:
    def __init__(self, marks):
        self.marks = marks


s1 = Student(85)

print(s1.marks)   # 85

s1.marks = 150    # Invalid marks, but Python allows it
print(s1.marks)  # 150
```

Python allows us to assign any value to `marks`, even if that value is invalid.

For example:

- Marks cannot be negative.
- Marks cannot be greater than 100.

We need a mechanism through which we can **control how an attribute is read and modified**.

Getters and setters allow us to do this.

---

# 2. Understanding Name Mangling

Before understanding getters and setters, we need to understand why we sometimes write attributes with double underscores.

## Normal attribute

```python
class Student:
    def __init__(self, marks):
        self.marks = marks
```

We can access and modify it from outside the class:

```python
s1 = Student(85)

print(s1.marks)
s1.marks = 95
```

The attribute `marks` is directly accessible.

## Double underscore attribute

```python
class Student:
    def __init__(self, marks):
        self.__marks = marks
```

When an attribute begins with two underscores, such as `__marks`, Python performs a process called **name mangling**.

Python internally changes the attribute name by adding the class name before the attribute.

For example:

```python
self.__marks
```

Inside the `Student` class is internally transformed approximately into:

```python
self._Student__marks
```

<text color="info" weight="medium">Name mangling is a mechanism that helps prevent accidental access or modification of attributes from outside the class. It does not make an attribute truly private or secure.</text>

### Example

```python
class Student:
    def __init__(self, marks):
        self.__marks = marks


s1 = Student(85)

print(s1.__marks)          # Error
print(s1._Student__marks) # 85
```

### Output

```text
AttributeError
85
```

The first statement fails because `__marks` is name-mangled.

However, it can still be accessed using its mangled name:

```python
s1._Student__marks
```

We generally avoid accessing it this way because it bypasses the class's intended interface.

### Remember

| Attribute | Meaning |
|---|---|
| `marks` | Normal public attribute |
| `_marks` | Single underscore conventionally indicates internal use |
| `__marks` | Triggers name mangling |

We use `__marks` in this lesson because we want to control access to the stored marks.

---

# 3. What is a Getter?

A **getter** is used to retrieve or read the value of an attribute.

In Python, we can create a getter using the `@property` decorator.

### Syntax

```python
@property
def attribute_name(self):
    return self.__attribute_name
```

- `@property` makes the method behave like an attribute when accessed.
- The method returns the value we want the user to read.
- We do not use parentheses while accessing a property.

---

## Example: Getter

```python
class Student:
    def __init__(self, marks):
        self.__marks = marks

    @property
    def marks(self):
        return self.__marks


s1 = Student(85)

print(s1.marks)
```

### Output

```text
85
```

### How does it work?

When we write:

```python
print(s1.marks)
```

Python automatically calls the getter:

```python
@property
def marks(self):
    return self.__marks
```

The getter retrieves the value stored in `__marks` and returns it.

We don't call it like a normal method.

```python
s1.marks       # Correct
s1.marks()     # Incorrect
```

---

# 4. What is a Setter?

A **setter** is used to modify or update the value of an attribute.

In Python, we create a setter using the `@attribute_name.setter` decorator.

### Syntax

```python
@attribute_name.setter
def attribute_name(self, value):
    self.__attribute_name = value
```

Here:

- `@attribute_name.setter` associates the setter with the existing property.
- `value` receives the value assigned by the user.
- We can validate the value before updating the actual attribute.

---

# 5. Getter and Setter Together

Let's create a `Student` class that allows marks to be read and updated, but only if the new marks are valid.

```python
class Student:
    def __init__(self, marks):
        self.__marks = marks

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value
        else:
            print("Invalid marks!")


s1 = Student(85)

# Getter
print(s1.marks)

# Setter
s1.marks = 95

print(s1.marks)
```

### Output

```text
85
95
```

---

## 6. Understanding the Getter and Setter

### Getter

```python
@property
def marks(self):
    return self.__marks
```

When we execute:

```python
print(s1.marks)
```

Python calls the getter automatically and returns the value of `__marks`.

<text weight="medium">Flow:</text>

<box background="surface-tertiary" border radius="lg" padding={3} gap={1}>
  <text textAlign="center" weight="medium">`s1.marks`</text>
  <text textAlign="center" color="secondary">↓</text>
  <text textAlign="center">Getter is called</text>
  <text textAlign="center" color="secondary">↓</text>
  <text textAlign="center">Returns `self.__marks`</text>
  <text textAlign="center" color="secondary">↓</text>
  <text textAlign="center" weight="medium">Value is displayed</text>
</box>

### Setter

```python
@marks.setter
def marks(self, value):
    if 0 <= value <= 100:
        self.__marks = value
    else:
        print("Invalid marks!")
```

When we execute:

```python
s1.marks = 95
```

Python automatically calls the setter and passes `95` to the `value` parameter.

<text weight="medium">Flow:</text>

<box background="surface-tertiary" border radius="lg" padding={3} gap={1}>
  <text textAlign="center" weight="medium">`s1.marks = 95`</text>
  <text textAlign="center" color="secondary">↓</text>
  <text textAlign="center">Setter is called</text>
  <text textAlign="center" color="secondary">↓</text>
  <text textAlign="center">`value = 95`</text>
  <text textAlign="center" color="secondary">↓</text>
  <text textAlign="center">Validation: Is it between 0 and 100?</text>
  <text textAlign="center" color="secondary">↓</text>
  <text textAlign="center" weight="medium">Valid → Update `__marks`</text>
</box>

---

# 7. What Happens When We Assign Invalid Marks?

```python
s1 = Student(85)

s1.marks = 150

print(s1.marks)
```

### Output

```text
Invalid marks!
85
```

The setter rejects the invalid value. Therefore, the original marks remain `85`.

### Dry Run

| Step | Operation | Result |
|---|---|---|
| 1 | Initial marks | 85 |
| 2 | Assign `s1.marks = 150` | Setter called |
| 3 | `value = 150` | Value received |
| 4 | Check `0 <= 150 <= 100` | False |
| 5 | Display message | Invalid marks! |
| 6 | Update attribute | No |
| 7 | Final marks | 85 |

---

# 8. Complete Student Class

Let's add the student's name along with marks.

```python
class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if value.strip() != "":
            self.__name = value
        else:
            print("Name cannot be empty!")

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value
        else:
            print("Marks must be between 0 and 100!")


s1 = Student("Rahul", 85)

# Reading values
print("Name:", s1.name)
print("Marks:", s1.marks)

# Updating values
s1.name = "Amit"
s1.marks = 95

print("\nAfter updating:")
print("Name:", s1.name)
print("Marks:", s1.marks)

# Invalid marks
s1.marks = 150

print("\nFinal marks:", s1.marks)
```

### Output

```text
Name: Rahul
Marks: 85

After updating:
Name: Amit
Marks: 95
Marks must be between 0 and 100!

Final marks: 95
```

---

# 9. Getters Can Also Return Calculated Values

A getter doesn't necessarily have to return the exact value stored in an attribute.

It can also calculate a value and return it.

For example, a product may have an original price of ₹1,000. We may want to access different prices:

- Original price
- 10% discount price
- 50% discount price
- Clearance price after 80% discount

Instead of calculating these values repeatedly outside the class, we can create properties for them.

## Example: Product Pricing

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price

    @property
    def original_price(self):
        return self.__price

    @original_price.setter
    def original_price(self, value):
        if value > 0:
            self.__price = value
        else:
            print("Invalid price!")

    @property
    def discounted_price(self):
        return self.__price * 0.90

    @property
    def half_price(self):
        return self.__price * 0.50

    @property
    def clearance_price(self):
        return self.__price * 0.20


p1 = Product("Keyboard", 1000)

print("Original Price:", p1.original_price)
print("10% Discount Price:", p1.discounted_price)
print("Half Price:", p1.half_price)
print("80% Discount Price:", p1.clearance_price)
```

### Output

```text
Original Price: 1000
10% Discount Price: 900.0
Half Price: 500.0
80% Discount Price: 200.0
```

### Understanding the Calculations

| Property | Calculation | Result |
|---|---|---:|
| Original Price | 1000 | ₹1,000 |
| 10% Discount | 1000 × 0.90 | ₹900 |
| 50% Discount | 1000 × 0.50 | ₹500 |
| 80% Discount | 1000 × 0.20 | ₹200 |

Notice that we can access all calculated values like normal attributes:

```python
p1.original_price
p1.discounted_price
p1.half_price
p1.clearance_price
```

We don't need to write parentheses.

---

## 10. Updating the Original Price

Now let's change the original price from ₹1,000 to ₹2,000.

```python
p1.original_price = 2000

print("Original Price:", p1.original_price)
print("10% Discount Price:", p1.discounted_price)
print("Half Price:", p1.half_price)
print("80% Discount Price:", p1.clearance_price)
```

### Output

```text
Original Price: 2000
10% Discount Price: 1800.0
Half Price: 1000.0
80% Discount Price: 400.0
```

### Why did all prices change?

All calculated getters use the same underlying attribute:

```python
self.__price
```

When the setter updates `__price` from `1000` to `2000`, all properties automatically calculate using the new value.

We do not need to manually update each discounted price.

<box border radius="lg" padding={3} gap={1}>
  **The important concept**

  Setter updates the original data.

  Getter returns the requested value calculated from that data.

  Updating the original price automatically affects every calculated property.
</box>

---

# 11. What if the Setter Receives an Invalid Price?

```python
p1.original_price = -500

print(p1.original_price)
```

Output:

```text
Invalid price!
2000
```

The setter checks the price before updating it.

```python
@original_price.setter
def original_price(self, value):
    if value > 0:
        self.__price = value
    else:
        print("Invalid price!")
```

Since `-500` is not a valid price, the original value of `2000` remains unchanged.

---

# 12. What Happens Internally?

When we write:

```python
p1.original_price = 2000
```

Python calls the setter.

It is conceptually similar to:

```python
Product.original_price.fset(p1, 2000)
```

When we write:

```python
p1.original_price
```

Python calls the getter.

It is conceptually similar to:

```python
Product.original_price.fget(p1)
```

You do not need to use `.fget` or `.fset` in normal programming. Python automatically handles this when you use property syntax.

---

# 13. Important Rules of `@property`

### Rule 1: Getter uses `@property`

```python
@property
def marks(self):
    return self.__marks
```

This allows:

```python
s1.marks
```

### Rule 2: Setter uses the same property name

```python
@marks.setter
def marks(self, value):
    self.__marks = value
```

The setter must use the same property name, `marks`.

### Rule 3: Setter receives the assigned value

```python
s1.marks = 90
```

The `90` is passed to `value`.

### Rule 4: Getter and setter are not called manually

Correct:

```python
s1.marks
s1.marks = 90
```

Incorrect:

```python
s1.marks()
s1.marks(90)
```

### Rule 5: The internal attribute should be different from the property name

Correct:

```python
@property
def marks(self):
    return self.__marks
```

Incorrect:

```python
@property
def marks(self):
    return self.marks
```

The incorrect version calls the same property again, causing infinite recursion.

---

# 14. Summary

| Concept | Purpose | Example |
|---|---|---|
| Name Mangling | Makes accidental direct access harder | `__marks` |
| `@property` | Reads/retrieves an attribute | `s1.marks` |
| `@marks.setter` | Updates an attribute | `s1.marks = 90` |
| Validation | Prevents invalid data from being stored | `if 0 <= value <= 100` |
| Calculated Property | Returns calculated values | `p1.discounted_price` |

### Remember

- `__marks` is the internal attribute where the value is stored.
- `@property` is used to read the value.
- `@marks.setter` is used to control updates.
- Setters can validate data before updating it.
- Name mangling is not security; it helps avoid accidental access.
- Getters can return stored or calculated values.
- Updating an underlying attribute can automatically affect all calculated properties.

---

# Practice Questions

## Question 1 — Bank Account

Create a `BankAccount` class.

Requirements:

- Store balance in `__balance`.
- Create a getter called `balance`.
- Create a setter for `balance`.
- Balance cannot be negative.

Test:

1. Create an account with ₹5,000.
2. Print balance.
3. Update balance to ₹8,000.
4. Try to set balance to `-1000`.
5. Print the final balance.

Expected output:

```text
Balance: 5000
Updated Balance: 8000
Invalid balance!
Final Balance: 8000
```

---

## Question 2 — Employee Salary

Create an `Employee` class.

Requirements:

- Store salary in `__salary`.
- Create a getter property called `salary`.
- Create a setter for `salary`.
- Salary must be greater than zero.

Test:

- Initial salary: `25000`
- Update salary to `30000`
- Try to update salary to `0`
- Display final salary

Expected output:

```text
Salary: 25000
Updated Salary: 30000
Invalid salary!
Final Salary: 30000
```

---

## Question 3 — Temperature Converter

Create a `Temperature` class.

Requirements:

- Store Celsius temperature in `__celsius`.
- Create a getter and setter for `celsius`.
- Temperature cannot be less than `-273.15`.
- Create a getter called `fahrenheit` to convert Celsius to Fahrenheit.

Formula:

\[
F = (C \times 1.8) + 32
\]

Test:

- Initial Celsius: `25`
- Update Celsius to `40`
- Try setting Celsius to `-300`

Expected output:

```text
Celsius: 25
Fahrenheit: 77.0

Updated Celsius: 40
Updated Fahrenheit: 104.0

Invalid temperature!
Final Celsius: 40
```

---

## Question 4 — Product Pricing

Create a `Product` class.

Requirements:

- `__price` as private attribute.
- Getter for `original_price`.
- Setter for `original_price` which accepts only positive values.
- Getter for `discounted_price` (10% off).
- Getter for `half_price` (50% off).
- Getter for `clearance_price` (80% off).

Create a product priced at `5000`.

Display all prices. Update the original price to `10000` and display all prices again.

---

## Question 5 — Predict the Output

Without executing the program, predict its output.

```python
class Student:
    def __init__(self, marks):
        self.__marks = marks

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value
        else:
            print("Invalid marks!")


s1 = Student(70)

s1.marks = 90
print(s1.marks)

s1.marks = 120
print(s1.marks)

s1.marks = 40
print(s1.marks)
```

Expected output:

```text
90
Invalid marks!
90
40
```

---

## Question 6 — Understanding Name Mangling

Observe the following code:

```python
class Mobile:
    def __init__(self, battery):
        self.__battery = battery


m1 = Mobile(80)

print(m1.__battery)
print(m1._Mobile__battery)
```

Answer the following:

1. Which line causes an error?
2. Why does `__battery` cause name mangling?
3. What is the internally mangled name of `__battery`?
4. Why does `_Mobile__battery` work?
5. Does name mangling make an attribute truly private?
6. Why should we avoid accessing mangled attributes directly?

---

## Question 7 — Find the Mistake

The following code contains a mistake. Identify and correct it.

```python
class Student:
    def __init__(self, marks):
        self.__marks = marks

    @property
    def marks(self):
        return self.marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value


s1 = Student(80)
print(s1.marks)
```

Explain why the code does not work correctly and how the getter should return the stored value.

---

## Question 8 — Create Your Own Class

Create a `Laptop` class with the following:

- Private attribute `__price`
- Getter for `price`
- Setter for `price`
- Price must be greater than zero
- Getter for `discounted_price` that returns price after a 15% discount
- Getter for `half_price` that returns 50% of the original price

Test it with an initial price of `60000`.

Then:

1. Display original price.
2. Display discounted price.
3. Display half price.
4. Update the price to `80000`.
5. Display all prices again.
6. Try to set the price to `-1000`.
7. Display the final price.

