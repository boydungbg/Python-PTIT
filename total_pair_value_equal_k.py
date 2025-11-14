"""CẶP SỐ CÓ TỔNG BẰNG K

Viết chương trình nhận vào một danh sách các số nguyên và một số nguyên k. Tìm tất cả các cặp số trong danh sách có tổng bằng k và in ra các cặp đó. Nếu không có cặp nào, thông báo không tìm thấy.

Các cặp số được in ra theo thứ tự xuất hiện của số đầu tiên trong cặp

Input:

- Dòng đầu tiên ghi số bộ test

Mỗi bộ test gồm 2 dòng

            - Dòng thứ nhất ghi danh sách, gồm các phần tử cách nhau bởi một hoặc nhiều dấu cách

            - Dòng tiếp theo ghi số k

Output:

Các cặp số tìm được theo format (a, b) trong đó a là số hạng đầu tiên. Mỗi cặp số cách nhau bởi dấu cách. Nếu không tìm thấy in ra NO
"""

test = int(input())
for _ in range(test):
    arr = input().split()
    arr_number = [int(x) for x in arr]
    k = int(input())
    n = len(arr_number)
    used = [False] * n
    pair_list = []
    for i in range(n):
        if used[i]:
            continue
        for j in range(i + 1, n):
            if not used[j] and arr_number[i] + arr_number[j] == k:
                pair_list.append(f"({arr_number[i]}, {arr_number[j]})")
                used[i] = used[j] = True
                break
    if pair_list:
        print(" ".join(pair_list))
    else:
        print("NO")
