from app import *

assert dang_ky("L01", "SV01") is True
assert dang_ky("L01", "SV01") is False   # Trùng sinh viên
assert dang_ky("L01", "SV02") is True
assert dang_ky("L01", "SV03") is False   # Đã đủ sĩ số (2)
assert dang_ky("L99", "SV01") is False   # Lớp không tồn tại
print("Test dang_ky thanh cong!")