age = 17
citizenship = True

is_eligible = age >= 18 and citizenship == True
print(f"Age {age}, Citizenship {citizenship}: Can vote? {is_eligible}")

age = 20
citizenship = True
is_eligible = age >= 18 and citizenship == True
print(f"Age {age}, Citizenship {citizenship}: Can vote? {is_eligible}")

age = 15
citizenship = True
is_eligible = age >= 18 and citizenship == True
print(f"Age {age}, Citizenship {citizenship}: Can vote? {is_eligible}")

age = 18
citizenship = False
is_eligible = age >= 18 and citizenship == True
print(f"Age {age}, Citizenship {citizenship}: Can vote? {is_eligible}")