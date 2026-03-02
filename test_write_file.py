from functions.write_file import write_file

print("Result for existing file")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print()

print("Result for new file")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print()

print("Result for file outside of its directory")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
print()