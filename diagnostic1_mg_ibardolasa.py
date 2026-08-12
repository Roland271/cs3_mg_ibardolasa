mars_gravity = 0.38
jupiter_gravity = 2.34
moon_gravity = 0.16

print("input earthweight & destination")
earthweight = float(input("earthweight: "))
destination = input("destination: ")

def calculate_space_weight(earthweight, destination):
    if destination == "mars":
        return earthweight * mars_gravity
    elif destination == "jupiter":
        return earthweight * jupiter_gravity
    elif destination == "moon":
        return earthweight * moon_gravity
    else:
        return None

result = calculate_space_weight(earthweight, destination)
print(f"Space weight on {destination}: {result}")


print (calculate_space_weight(70, "mars"))