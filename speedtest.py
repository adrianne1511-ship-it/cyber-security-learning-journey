import time

paragraph = "Python is a popular programming language. It is easy to learn and can be used for many different purposes. Programming helps us solve problems and create useful applications."

print("Retype the following paragraph:")
print()
print(paragraph)
print()

input("Press Enter when you are ready to start the timer...")

print("The timer has started! Retype the paragraph below.")
print("Press Enter when you have finished.")

start_time = time.time()

user_text = input("")

end_time = time.time()

total_time = end_time - start_time

print("You took", round(total_time, 2), "seconds to retype the paragraph.")