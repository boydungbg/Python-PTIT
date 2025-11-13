"""
Một số được xem là số may mắn nếu chỉ có các chữ số 4 và 7. Cho số nguyên dương N không quá 200 chữ số. Hãy kiểm tra xem N có phải số may mắn hay không.

Input

Dòng đầu ghi số bộ test (không quá 10).

Mỗi test ghi số nguyên dương N không quá 200 chữ số.

Output

Với mỗi test, ghi ra YES hoặc NO tùy thuộc kết quả kiểm tra
Ví dụ

40047 NO

7747774 YES
"""

def check_lucky_number(string : str):
  for char in string:
    number = int(char)
    if (number != 7 and number != 4):
      return False
  return True


int_test = int(input())
if int_test > 10:
  exit()

for n in range(int_test):
  int_string = input()

  if len(int_string) > 200:
    print("NO")
    exit()

  result = check_lucky_number(int_string)
  if result:
    print("YES")
  else:
    print("NO")