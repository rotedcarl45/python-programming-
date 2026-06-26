def str_length(s):
    # Base case: empty string has length 0
    if s == "":
        return 0
    # Recursive case: 1 + length of string without first char
    return 1 + str_length(s[1:])

ch = "hello   ll"
print(str_length(ch))