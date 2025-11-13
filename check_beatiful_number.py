"""
Một số nguyên dương được gọi là đẹp nếu số đó chỉ có hai chữ số khác nhau và các chữ số ở cách nhau 2 vị trí đều bằng nhau. Ví dụ: 121, 1313131, 5656 …

Viết chương trình kiểm tra một số có phải số đẹp hay không?

Input

Dòng đầu ghi số bộ test. Mỗi bộ test ghi một số nguyên dương N (lớn hơn 10 và có không quá 18 chữ số) trên một dòng.

Output

Với mỗi bộ test, ghi ra YES hoặc NO tùy thuộc kết quả kiểm tra.
"""

test = int(input())

for _ in range(test):
    N = int(input())
    if N < 10:
        exit()
        
    if len(str(N)) > 18:
        exit()
        
    isBeautiNumber = True
    N = str(N)
    if N[0] == N[1]:
        isBeautiNumber = False
        
    for i in range(2, len(N), 2):
        if N[0] != N[i]:
            isBeautiNumber = False
            break

    for i in range(3, len(N), 2):
        if N[1] != N[i]:
            isBeautiNumber = False
            break

    if isBeautiNumber:
        print("YES")
    else:
        print("NO")