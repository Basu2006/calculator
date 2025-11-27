import sys

if len(sys.argv) != 3:
    print("Usage: python bmi_calculator.py <weight> <height>")
    sys.exit()

weight = float(sys.argv[1])
height = float(sys.argv[2])

bmi = weight / (height * height)

print("BMI:", bmi)
