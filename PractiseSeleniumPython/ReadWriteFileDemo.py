#Write a Python script that opens the file, reads through it line by line, counts how many lines it has, and prints the total count.

file = open("../text.txt")
con=file.readlines()
print("{}{}".format("Total number of lines: ",len(con)))
file.close


with open ("../text.txt", "r")as reader:
    content=reader.readlines()
    for line in reversed(content):
        print(line)
    with open ("../text.txt", "w") as writer:
        for line in reversed(content):
            writer.write(line)