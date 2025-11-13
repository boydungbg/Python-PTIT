"""
Cho hai số nguyên dương a và b. Hãy kiểm tra xem ước số chung lớn nhất của hai số này có tổng chữ số là nguyên tố hay không.

Ví dụ a = 42, b = 28, ước số chung lớn nhất = 14. Tổng chữ số của ước số chung là 1+4=5 là một số nguyên tố.

Input

Dòng đầu ghi số bộ test. Mỗi test ghi trên một dòng hai số nguyên dương a,b (không quá 6 chữ số)

Output

Ghi ra YES hoặc NO tùy thuộc kết quả kiểm tra
"""

import math


def large_common_convention_number(a: int, b: int) -> int:
    number = min(a, b)
    large_common_number = 0
    for i in range(1, number + 1):
        if a % i == 0 and b % i == 0:
            large_common_number = i
    return large_common_number


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def total_number(n: int) -> int:
    n = str(n)
    total = 0
    for i in n:
        total = total + int(i)
    return total


test = int(input())

for _ in range(test):
    [a, b] = input().split(" ")
    if len(a) > 6 or len(b) > 6:
        exit()
    a = int(a)
    b = int(b)
    number = large_common_convention_number(a, b)
    if is_prime(total_number(number)):
        print("YES")
    else:
        print("NO")
