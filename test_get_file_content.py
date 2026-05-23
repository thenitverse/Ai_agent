from functions.get_file_content import get_file_content
result = get_file_content("calculator","lorem.txt")
print("Length:",len(result))
print("End of content:",result[-80:])
print(get_file_content("calculator","main.py"))
print(get_file_content("calculator","pkg/calculator.py"))
print(get_file_content("calculator","/bin/cat"))
print(get_file_content("calculator","pkg/does_not_exist.py"))
