"""
Một số nguyên dương được gọi là số tăng giảm nếu thỏa mãn các điều kiện:

Có từ 3 chữ số trở lên
Tìm ra một vị trí trong dãy chữ số sao cho từ bên trái đến vị trí đó thỏa mãn thứ tự tăng dần (tăng chặt) còn từ vị trí đó đến hết thì thỏa mãn thứ tự giảm dần (giảm chặt).

Viết chương trình kiểm tra một số có phải số tăng giảm hay không.

Input

Dòng đầu ghi số bộ test. Mỗi bộ test viết trên một dòng số nguyên dương N không quá 18 chữ số

Output

Với mỗi bộ test, ghi ra YES hoặc NO tùy thuộc kết quả kiểm tra."""


# test = int(input())
# for _ in range(test):
#     n = input()
    
#     # Kiểm tra có ít nhất 3 chữ số
#     if len(n) < 3:
#         print("NO")
#         continue
    
#     # Tìm vị trí đỉnh (peak)
#     peak = -1
#     for i in range(1, len(n) - 1):
#         # Kiểm tra có phải đỉnh: trước tăng, sau giảm
#         left_increasing = all(int(n[j]) < int(n[j+1]) for j in range(i))
#         right_decreasing = all(int(n[j]) > int(n[j+1]) for j in range(i, len(n)-1))
        
#         if left_increasing and right_decreasing:
#             peak = i
#             break
    
#     if peak != -1:
#         print("YES")
#     else:
#         print("NO")

test = int(input())

for _ in range(test):
    N = input()
    
    if len(N) < 3:
        print("NO")
        continue

    indexLargeNumber = 0
    for i in range(1, len(N)):
        if (int(N[indexLargeNumber]) < int(N[i])):
            indexLargeNumber = i
        elif int(N[indexLargeNumber]) >= int(N[i]):
            break
   
    if indexLargeNumber == 0:
        print("NO")
        continue
    if indexLargeNumber == len(N) - 1:
        print("NO")
        continue
    
    for j in range(indexLargeNumber + 1, len(N)):
        if int(N[indexLargeNumber]) > int(N[j]):
            indexLargeNumber = j
        else:
            break
    
    if indexLargeNumber == len(N) - 1:
        print("YES")
    else:
        print("NO")