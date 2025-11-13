"""
Cho ba số nguyên dương a, K, N. Hãy liệt kê tất cả các số nguyên dương b thỏa mãn cả hai điều kiện:

a + b ≤ N
a + b chia hết cho K

Input

Chỉ có một dòng ghi ba số nguyên dương theo thứ tự a, K, N (không quá 9 chữ số).

Output

Ghi ra lần lượt các số b tìm được theo thứ tự tăng dần.

Nếu không tìm được số nào in ra -1
"""

a, K, N = map(int, input().split())

m_min = a // K + 1
m_max = N // K

if m_min > m_max:
    print(-1)
else:
    res = []
    for m in range(m_min, m_max + 1):
        b = m * K - a
        # b chắc chắn >0 và a+b <= N vì cách chọn m
        res.append(str(b))
    print(" ".join(res))