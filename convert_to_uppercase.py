"""
Viết chương trình nhập vào một xâu ký tự S có độ dài không quá 100 và chuyển xâu đã nhập thành chữ in hoa.

Input:

Chỉ có một dòng ghi xâu S.

Output:

Ghi ra kết quả trên một dòng.
"""

intput_string = input()

# print(str.upper(intput_string))

new_string = ""
for char in intput_string:
    number = ord(char)
    if number >= 65 and number <= 90:
        new_string = new_string + char
        continue
    if number >= 97 and number <= 122:
        new_string = new_string + chr(number - 32)
        continue
    new_string = new_string + char

print(new_string)
