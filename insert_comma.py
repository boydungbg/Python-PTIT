"""
Khi  viết giá trị số nguyên trong Tiếng Anh, người ta thường thêm dấu phẩy để phân tách các nhóm 3 chữ số (tính từ cuối). Ví dụ số 153920529 được viết lại thành 153,920,529.

Cho số nguyên dương N trong phạm vi số int (không quá 2 tỷ). Hãy chèn dấu phẩy vào N theo quy tắc trên.

Input

Chỉ có 1 số N

Output

Kết quả sau khi đã chèn dầu phẩy
"""
import string

n = int(input())

if n > 2000000000:
    exit()
    
s = str(n)
res = []

# Duyệt từ cuối lên đầu, mỗi lần lấy 3 chữ số
for i in range(len(s), 0, -3):
    start = max(0, i - 3)
    res.insert(0, s[start:i])

print(",".join(res))
