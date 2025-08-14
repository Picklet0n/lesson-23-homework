test_dict = {"Fred" : 67, "is" : 67, "very" : 67, "amazing": 67, "!": 1}

print("The original dictionary is: " , str(test_dict))

n = 67
freq = 0

for key in test_dict:
    if test_dict[key] == n:
        freq += 1

print(f"The frequency of {n} is: " , freq)