"""
Nhập xâu ký tự S có độ dài không quá 100. Một từ được định nghĩa là một dãy ký tự không có khoảng trống.  

Hãy tách xâu S thành các từ, mỗi từ in trên một dòng.

Input:

Chỉ có một dòng ghi xâu S (độ dài không quá 100)

Output:

Ghi ra kết quả.
"""

str = input().strip()

if len(str) > 100:
    exit()
    
arr_str = str.split(" ")
for w in range(len(arr_str)):
    print(arr_str[w])