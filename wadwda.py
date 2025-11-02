def binary_to_decimal(binary_string):
    decimal_value = 0
    binary_string = binary_string[::-1]
    for i in range(len(binary_string)):
        if binary_string[i] == '1':
            decimal_value += 2**i
    return decimal_value

binary_input = input("Enter a binary number: ")
decimal_output = binary_to_decimal(binary_input)
print(f"The decimal value of binary {binary_input} is {decimal_output}")