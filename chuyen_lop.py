def chuyen_lop(ma_sv, lop_cu, lop_moi):
    obj_cu = None
    obj_moi = None
    for l in lop:
        if l["ma"] == lop_cu:
            obj_cu = l
        if l["ma"] == lop_moi:
            obj_moi = l
    if obj_cu is None or obj_moi is None:
        return False
    if ma_sv not in obj_cu["ds_sv"]:
        return False
    if len(obj_moi["ds_sv"]) >= obj_moi["si_so"] or ma_sv in obj_moi["ds_sv"]:
        return False
    obj_cu["ds_sv"].remove(ma_sv)
    obj_moi["ds_sv"].append(ma_sv)
    return True