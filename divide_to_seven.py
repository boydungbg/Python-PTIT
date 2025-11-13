"""
Cho một số nguyên dương N. Mỗi bước bạn thực hiện tính tổng của N với giá trị số đảo ngược của N. Bạn sẽ dừng lại khi gặp giá trị chia hết cho 7 hoặc khi đã thực hiện quá 1000 bước lặp.

Hãy tính giá trị chia hết cho 7 tìm được theo thủ tục trên hoặc ghi ra -1 nếu không thể tìm ra đáp án.

Input:

Dòng đầu ghi số bộ test (không quá 1000).

Mỗi test ghi số N (1 ≤ N ≤ 1018)

Output:

Ghi ra giá trị chia hết cho 7 đầu tiên tìm được. Hoặc số -1 nếu không thể tìm được đáp án.
"""

test = int(input())

if test > 1000:
    exit()
    
for _ in range(test):
    N = input()
    N = int(N)
    if N < 0:
        exit()
    elif N > pow(10, 18):
        exit()
    
    step = 0
    while(step <= 1000):
        if N % 7 == 0:
            print(N)
            break
        N = N + int(str(N)[::-1])
        step +=1
    else:
        print(-1)