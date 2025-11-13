"""
Cho số nguyên dương N. Hãy kiểm tra xem N có thỏa mãn đồng thời hai tính chất sau đây hay không?

Tổng chữ số của N chia hết cho 10
Các chữ số cạnh nhau đều khác nhau đúng 2 đơn vị

Input

Dòng đầu ghi số bộ test. Mỗi bộ test ghi trên một dòng số nguyên dương N. N có ít nhất 3 chữ số nhưng không quá 18 chữ số.

Output

Ghi ra YES hoặc NO tùy thuộc kết quả kiểm tra
"""
import math
test = int(input())

for _ in range(test):
    n = input()
    if len(n) < 3 or len(n) > 18:
        exit()
    total = 0
    
    isStepTwo = True
    for i in range(len(n)):
        total += int(n[i])
        nextIndex = i + 1
        if nextIndex < len(n) and abs(int(n[i]) - int(n[nextIndex])) != 2:
            isStepTwo = False
            break
    
    if isStepTwo and total % 10 == 0:
        print("YES")
    else:
        print("NO")