import time

name = input("What is your name?: ")
time.sleep(5)
intro = "Hello World"
current_time = time.ctime()
intro_a = (f"I am {name}, {intro}")

print(intro_a)
print(current_time)