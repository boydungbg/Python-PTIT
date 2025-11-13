"""
Viết chương trình nhận vào một danh sách các số nguyên từ người dùng. Xóa tất cả các phần tử trùng lặp, chỉ giữ lại lần xuất hiện đầu tiên của mỗi phần tử, đồng thời giữ nguyên thứ tự ban đầu. In danh sách sau khi xử lý.

Input:

- Dòng thứ nhất ghi số phần tử k của danh sách

- k dòng tiếp theo, mỗi dòng ghi một phần tử

Output:

Danh sách được xóa phần tử trùng lặp, mỗi phần tử cách nhau một dấu cách
"""

k = int(input())
arr = [int(input()) for _ in range(k)]
result = []
seen = set()
for x in arr:
    if x not in seen:
        result.append(x)
        seen.add(x)
print(*result)