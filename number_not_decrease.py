"""
Một số được gọi là số không giảm nếu không có cặp chữ số cạnh nhau (i, i+1) nào mà số thứ i lớn hơn số thứ i+1.

Viết chương trình kiểm tra số nguyên dương có thỏa mãn là số không giảm hay không.

Input

Dòng đầu ghi số bộ test (không quá 10).

Mỗi dòng ghi một số nguyên dương (không quá 500 chữ số).

Output

Ghi ra YES nếu đó là số không giảm. NO nếu ngược lại
"""

test = int(input())

if test > 10:
    exit()

for _ in range(test):
    input_number = input()
    if len(input_number) > 500:
        exit()
    if int(input_number) < 0:
        exit()
    currentIndex = 0
    nextIndex = currentIndex + 1
    isNotDecrease = True
    while currentIndex < (len(input_number) - 1):
        currentNumber = int(input_number[currentIndex])
        nextNumber = int(input_number[nextIndex])
        if currentNumber > nextNumber:
            isNotDecrease = False
            break
        currentIndex = nextIndex
        nextIndex = currentIndex + 1
        continue
        

    if isNotDecrease:
        print("YES")
    else:
        print("NO")
