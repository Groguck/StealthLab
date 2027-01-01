def text_to_binary(text):
    return "".join(format(ord(char), "08b") for char in text)

#def binary_to_text(binary):


# text = input("Enter text to convert to binary: ")
# binary = text_to_binary(text)
# print(binary)

