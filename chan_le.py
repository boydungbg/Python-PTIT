int_string = input()

if len(int_string) > 5:
  exit()

number = int(int_string)
if number % 2 == 0:
  print("CHAN")
else:
  print("LE")