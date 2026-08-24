import time

# 1. Enter the file path
file_path = input("Enter the file path: ")

# 2. Enter the content
content = input("Enter the content to be printed inside the file: ")

# 3. Enter the interval
interval = int(input("Enter the interval of time in seconds: "))

# 4. Enter how many times
times = int(input("How many times should it be printed? "))

# Automation
for i in range(times):
    with open(file_path, "a") as file:
        file.write(content + "\n")

    print(f"Content printed - {i + 1} time(s)")

    if i < times - 1:
        time.sleep(interval)

print("Task completed successfully!")