"""
TÁCH DANH SÁCH THÀNH CÁC DANH SÁCH CON

Viết chương trình nhận vào một danh sách và một số nguyên k. Tách danh sách thành các danh sách con, mỗi danh sách con chứa k phần tử (danh sách cuối cùng có thể chứa ít hơn k phần tử). In các danh sách con, đảm bảo thứ tự phần tử trong danh sách con phải được giữ nguyên

Input:

- Dòng đầu ghi số bộ test

- Mỗi bộ test trên 2 dòng

            - Dòng thứ nhất ghi danh sách các số nguyên cách nhau bởi một hoặc nhiều dấu cách

            - Dòng tiếp theo là số nguyên k

Output: danh sách con được tách ra theo đúng format trong ví dụ. Nếu không tách được (k≥ số phần tử của danh sách) thì ghi là INVALID
"""

test = int(input())

for _ in range(test):
    arr_number = input().split()
    k = int(input())
    n = len(arr_number)
    if k >= n or k <= 0:
        print("INVALID")
        continue
    arr_list = []
    for i in range(0, n, k):
        sub = arr_number[i:i+k]
        arr_list.append(f"[{', '.join(sub)}]")

    print(" ".join(arr_list))

