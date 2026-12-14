from app import *

assert dang_ky("L01", "SV01") is True
assert dang_ky("L01", "SV01") is False
assert dang_ky("L01", "SV02") is True
assert dang_ky("L01", "SV03") is False
assert dang_ky("L99", "SV01") is False
assert xem_lop() == 2 * HOC_PHI

assert chuyen_lop("SV01", "L01", "L02") is True    # Chuyển hợp lệ
assert chuyen_lop("SV01", "L01", "L02") is False   # Không còn ở lớp cũ
assert chuyen_lop("SV02", "L01", "L02") is True
assert chuyen_lop("SV02", "L02", "L02") is False   # Đã có trong lớp mới
assert chuyen_lop("SV01", "L02", "L99") is False   # Lớp mới không tồn tại
assert dang_ky("L03", "SV03") is True
assert dang_ky("L03", "SV04") is True
assert chuyen_lop("SV01", "L02", "L03") is False   # Lớp mới đã đầy (2/2)
assert xem_lop() == 4 * HOC_PHI

print("Tat ca kiem thu thanh cong!")