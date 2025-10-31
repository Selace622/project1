# with open('KW394.csv', 'r') as file:
#     content = file.read()
#     print(content)
#     abc = input("Enter something: ")
#     word_count = content.lower().count(abc.lower())
#     print(f"The word {abc} appears {word_count} times in the file.")





# with open('mega.txt', 'r') as file1:
#     content1 = file1.read()

# with open('suo.txt', 'r') as file2:
#     content2 = file2.read()

# with open('combined.txt', 'w') as outfile:
#     outfile.write(content1 + "\n" + content2)




# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# print(a + b)  # This will concatenate the strings



# add = lambda x, y: x + y
# print(add(3, 5))








def number(*args):
    if not args:
        return None
    return max(args)

print(number(3, 5, 7, 2, 8))
print(number(10, 4, 6))
print(number())  # Should return