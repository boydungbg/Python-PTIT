str_input = input()

if len(str_input) > 9:
  exit()
  
def check_caculate(input: str):
  left, right = input.split("=")
  
  value_left = eval(left.strip())
  value_right = eval(right.strip())
  
  if value_left == value_right:
    print("YES")
  else:
    print("NO")
    
check_caculate(str_input)
  