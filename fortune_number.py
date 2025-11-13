"""
Một số kết thúc bởi hai chữ số 86 được gọi là số phát lộc. Cho một số nguyên dương không quá 500 chữ số, hãy kiểm tra số đó có phải số phát lộc hay không.

Input

Dòng đầu ghi số bộ test. Mỗi bộ test ghi số nguyên dương cần kiểm tra (không quá 500 chữ số)

Output

Ghi ra kết quả kiểm tra tương ứng (YES hoặc NO)
"""

test = int(input())

for _ in range(test):
    number = input()
    if len(number) > 500:
        exit()
    elif int(number) < 0:
        exit()
    f = number[len(number) - 2 : len(number)]
    if f == "86":
        print("YES")
    else:
        print("NO")
