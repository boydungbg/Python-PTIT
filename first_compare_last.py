"""
Viết chương trình kiểm tra xem số nguyên dương N có thỏa mãn tính chất: nếu ta lấy hai chữ số đầu và hai chữ số cuối của nó thì sẽ tạo ra số có hai chữ số giống nhau hay không?

Input

Dòng đầu ghi số số test (không quá 20). Mỗi test là 1 số nguyên dương N có ít nhất 4 chữ số, nhưng không quá 18 chữ số.

Output

Ghi ra YES hoặc NO
"""

test = int(input())

if test > 20:
    exit()

for _ in range(test):
    input_test = input()
    if len(input_test) < 4 or len(input_test) > 18:
        exit()
    first = input_test[0:2]
    last = input_test[len(input_test) - 2 : len(input_test)]
    if (first == last):
      print("YES")
    else:
      print("NO")
