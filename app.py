MUC_PHAT = 7000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]


def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is not None:
                return False
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True
    return False


def xem_dang_muon():
    dem = 0
    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(f"{tb['ma']} - {tb['ten']} | Người mượn: {tb['nguoi_muon']} | Số ngày: {tb['so_ngay']}")
            dem += 1
    return dem


def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1
            ngay_tre = max(0, so_ngay_giu - tb["so_ngay"])
            tien_phat = ngay_tre * MUC_PHAT
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            return tien_phat
    return -1


if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
    print("Mượn TB01 (hợp lệ):", muon_thiet_bi("TB01", "25S1080036", 3))
    print("Mượn lại TB01 (đang bận):", muon_thiet_bi("TB01", "25S1020001", 2))
    print("Mượn TB99 (không tồn tại):", muon_thiet_bi("TB99", "25S1080036", 1))
    print("Mượn TB02 (hợp lệ):", muon_thiet_bi("TB02", "25S1020002", 5))
    so_luong = xem_dang_muon()
    print("Số lượng thiết bị đang mượn:", so_luong)
    print("Trả TB01 đúng hạn (phạt 0):", tra_thiet_bi("TB01", 3))
    print("Mượn lại TB01 sau khi trả:", muon_thiet_bi("TB01", "25S1020003", 2))
    print("Trả TB02 trễ 2 ngày (phạt 14000):", tra_thiet_bi("TB02", 7))
    print("Trả TB03 chưa mượn (-1):", tra_thiet_bi("TB03", 1))
    print("Trả TB99 không tồn tại (-1):", tra_thiet_bi("TB99", 1))