def xem_lop():
    tong_hoc_phi = 0
    for l in lop:
        so_dk = len(l["ds_sv"])
        print(f"{l['ma']} - {l['ten']}: {so_dk}/{l['si_so']}")
        tong_hoc_phi += so_dk * HOC_PHI
    return tong_hoc_phi
    