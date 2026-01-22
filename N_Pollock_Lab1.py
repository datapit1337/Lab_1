import math

#Part 1

#Area of a  circle with a radius of 5
r_circle = 5
area_circle = math.pi * r_circle ** 2
print ("Area of circle=", area_circle)

#Volume Of a Sphere with a radius of 3
r_sphere = 3
volume_sphere = (4/3)*math.pi * (r_sphere**3)
print ("Volume of sphere=", volume_sphere)

#Hypotenuse of a right triangle
a=3
b=4
c=math.sqrt((a**2)+(b**2))
print("hypotenuse=", c)

#Part 2

full_name = "Nicholas Sundance Pollock"

print("Full name:", full_name)
print("Name length:", len(full_name),"characters")

# Concatenate
first_name = "Nicholas"
last_name = "Pollock"
full_name_concat = first_name + " " + last_name
print("Concatenated First and Last Name:", full_name_concat)
print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())

#Part 3

age=35
height_feet=5.83
weight_lbs=210
print("Age:", age, "| type:", type(age))
print("Height (feet):", height_feet, "| type:", type(height_feet))
print("Weight (lbs):", weight_lbs, "| type:", type(weight_lbs))

#BMI

height_inches = height_feet * 12
bmi = (weight_lbs / (height_inches ** 2)) * 703

print("Height (inches):", height_inches)
print("BMI:", bmi)