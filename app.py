HOC_PHI = 20000  # Thay bằng 10000 * (1+1)

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]

def dang_ky(ma_lop, ma_sv):
    pass

def xem_lop():
    pass

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass

if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    assert dang_ky("L01", "SV01") is True
    assert dang_ky("L01", "SV01") is False
    assert dang_ky("L01", "SV02") is True
    assert dang_ky("L01", "SV03") is False
    assert dang_ky("L99", "SV01") is False
    assert xem_lop() == 2 * HOC_PHI
    print("Test xem_lop thanh cong!")