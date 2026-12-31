#input
inp = input()  #--> always string
#output
print()

# Basic assignment
a = 5
b = 5

# Assignment by reference (b points to the same object as a)
a = 5
b = a

# Chained assignment (all variables point to the same object)
a = b = 5

# Multiple assignment with different values
a, b = 5, 10

# Swapping variables
a, b = b, a  # a becomes 10, b becomes 5



# ============================================================
# VARIABLE NAMING RULES
# ============================================================

# Valid names
my_var = 5
myVar_ = 5
MY_VAR = 5
_my_var = 5
my_var_123 = 5
_ = 5  # underscore is a valid variable name
__ = 5  # double underscore is valid
x = 5
X = 5  # case-sensitive (x and X are different)
_ = 5

# Invalid names (these will cause SyntaxError)
# 1a = 5          # Cannot start with a digit
# my-var = 5      # Hyphen is not allowed (minus operator)
# my var = 5      # Space is not allowed
# True = 5        # Cannot use reserved keywords (True is a keyword)
# @myvar = 5      # Special characters except underscore are not allowed

# ============================================================
# COMMON NAMING CONVENTIONS (not enforced by Python)
# ============================================================

# snake_case - most common in Python
my_variable_name = 5

# camelCase
myVariableName = 5

# PascalCase
MyClass = "John"

# SCREAMING_SNAKE_CASE - used for constants
MAX_VALUE = 100
PI = 3.14159
