"""
Chữ số 4 và chữ số 7được xem là các chữ số may mắn.

Cho số nguyên dương N có không quá 18 chữ số. Hãy đếm xem số chữ số 4 cộng với số chữ số 7 trong N có phải bằng 4 hay bằng 7 hay không.

Input

Chỉ có số N

Output

Ghi ra YES hoặc NO tùy thuộc kết quả kiểm tra

Ví dụ

40047 NO

7747774 YES
"""

def check_lucky_number(string : str):
  count = 0
  for char in string:
    number = int(char)
    if (number == 7 or number == 4):
      count = count + 1
  return count


int_string = input()

if len(int_string) > 18:
  print("NO")
  exit()

number = check_lucky_number(int_string)
if number == 7 or number == 4:
  print("YES")
else:
  print("NO")