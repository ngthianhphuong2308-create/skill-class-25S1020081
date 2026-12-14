from app import *

assert dang_ky("L01", "SV01") is True
assert dang_ky("L01", "SV01") is False
assert dang_ky("L01", "SV02") is True
assert dang_ky("L01", "SV03") is False
assert dang_ky("L99", "SV01") is False
assert xem_lop() == 2 * HOC_PHI
print("Test xem_lop thanh cong!")