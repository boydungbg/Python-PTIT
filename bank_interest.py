"""
Ngân hàng thông báo lãi suất là X % mỗi năm.

Với số tiền gửi vào là N. Sau mỗi năm, tiền lãi sẽ được cộng dồn.

Hỏi sau bao nhiêu năm thì số tiền đạt được ít nhất là M.

Input

Dòng đầu ghi số bộ test.

Mỗi test viết 3 số thực (kiểu double) N, X và M. Trong đó 0<N<M<100000.
"""

import math

int_test = int(input())


def caculate_interest(N: float, X: float, M: float):
    return int(math.ceil(math.log(M / N) / math.log(1 + (X / 100))))

for n in range(int_test):
    int_string = input()
    [N, X, M] = int_string.split(" ")
    if float(N) < 0:
        exit()
    if float(M) < float(N):
        exit()
    if float(M) > 100000:
        exit()
    print(caculate_interest(float(N), float(X), float(M))) 
