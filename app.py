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

def xem_bai_xe():
    """In từng xe trong bãi gồm biển số, loại xe, giờ vào; trả về số chỗ còn trống."""
    for xe in bai_xe:
        print(
            f"Biển số: {xe['bien_so']} | Loại xe: {xe['loai']} | Giờ vào: {xe['gio_vao']}"
        )

    return SUC_CHUA - len(bai_xe)
