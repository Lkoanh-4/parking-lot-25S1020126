PHI_MOI_GIO = 7000
SUC_CHUA = 3 
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000} 
 
bai_xe = []  # mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...} 
 
 
def gui_xe(bien_so, loai, gio_vao): 
    pass 
 
 
def xem_bai_xe(): 
    pass 
 
 
def lay_xe(bien_so, gio_ra): 
    pass 
 
 
if __name__ == "__main__": 
    print("Quản lý nhà gửi xe") 
    
def gui_xe(bien_so, loai, gio_vao):
    """Thêm xe vào bai_xe, trả về True nếu hợp lệ, ngược lại trả về False."""
    if len(bai_xe) >= SUC_CHUA:
        return False

    if loai not in GIA_CO_BAN:
        return False

    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return False

    if not (0 <= gio_vao <= 23):
        return False

    bai_xe.append({
        "bien_so": bien_so,
        "loai": loai,
        "gio_vao": gio_vao,
    })
    return True