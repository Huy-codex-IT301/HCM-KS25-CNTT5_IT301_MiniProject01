"""Phần 1 (AI-0, FR-04): bộ test trường hợp biên cho LinkedQueue, LinkedStack và LichSac.

Tuân thủ C-06: dùng assert và try/except (không dùng pytest.raises).
Chạy: python -m pytest -q test_cua_toi.py
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def _kiem_tra_loi(loai_loi, thong_bao, ham):
    """Tiện ích kiểm tra ngoại lệ bằng try/except theo ràng buộc C-06."""
    try:
        ham()
    except loai_loi as err:
        assert str(err) == thong_bao, f'báo "{err}", cần "{thong_bao}"'
        return
    assert False, f'phải báo {loai_loi.__name__}("{thong_bao}")'


def test_queue_rong_va_ngoai_le():
    """Hàng đợi rỗng: size=0, is_empty=True, dequeue/peek báo IndexError, roi_hang trả False."""
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0 and q.to_list() == []
    assert q.roi_hang("A") is False
    _kiem_tra_loi(IndexError, "hàng đợi rỗng", q.dequeue)
    _kiem_tra_loi(IndexError, "hàng đợi rỗng", q.peek)


def test_queue_mot_phan_tu_lay_het_roi_them_lai():
    """Lấy phần tử cuối cùng phải đưa cả head và tail về None; thêm lại sau đó phải chạy đúng FIFO."""
    q = LinkedQueue()
    q.enqueue("A")
    assert q.size() == 1 and q.peek() == "A" and not q.is_empty()
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None and q.size() == 0 and q.is_empty()

    # Thêm lại sau khi hàng đã cạn
    q.enqueue("B")
    q.enqueue("C")
    assert q.size() == 2 and q.to_list() == ["B", "C"]
    assert q.dequeue() == "B" and q.dequeue() == "C"
    assert q.head is None and q.tail is None and q.size() == 0


def test_queue_roi_hang_moi_vi_tri():
    """roi_hang ở đầu, giữa, cuối, không có và nút duy nhất; luôn giữ đúng head, tail, _size."""
    q = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("X") is False and q.size() == 4

    # Xóa nút đầu
    assert q.roi_hang("A") is True and q.to_list() == ["B", "C", "D"] and q.size() == 3
    # Xóa nút cuối -> tail phải lùi về C, thêm E phải nối sau C
    assert q.roi_hang("D") is True and q.tail.value == "C" and q.size() == 2
    q.enqueue("E")
    assert q.to_list() == ["B", "C", "E"] and q.tail.value == "E" and q.size() == 3
    # Xóa nút giữa
    assert q.roi_hang("C") is True and q.to_list() == ["B", "E"] and q.size() == 2
    # Xóa tới khi còn 1 nút rồi xóa nút duy nhất
    assert q.roi_hang("B") is True and q.head is q.tail and q.head.value == "E"
    assert q.roi_hang("E") is True and q.head is None and q.tail is None and q.size() == 0
    # Thêm lại sau khi roi_hang làm rỗng hàng
    q.enqueue("F")
    assert q.to_list() == ["F"] and q.head is q.tail and q.size() == 1


def test_stack_rong_ngoai_le_va_clear():
    """Ngăn xếp rỗng báo IndexError; peek không xóa phần tử; clear() đưa về rỗng và push lại bình thường."""
    s = LinkedStack()
    assert s.is_empty() and s.size() == 0
    _kiem_tra_loi(IndexError, "ngăn xếp rỗng", s.pop)
    _kiem_tra_loi(IndexError, "ngăn xếp rỗng", s.peek)

    s.push("X")
    s.push("Y")
    assert s.peek() == "Y" and s.size() == 2
    s.clear()
    assert s.is_empty() and s.head is None and s.size() == 0
    _kiem_tra_loi(IndexError, "ngăn xếp rỗng", s.pop)

    s.push("Z")
    assert s.size() == 1 and s.pop() == "Z" and s.is_empty()


def test_lich_hoan_tac_lam_lai_khi_rong_va_trung():
    """Hoàn tác/làm lại khi rỗng trả None; đặt trùng báo ValueError và không làm mất danh sách cũ."""
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    _kiem_tra_loi(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("51K-111.11"))
    assert lich.ds_lich == ["51K-111.11"]


def test_lich_huy_dau_giua_cuoi_va_khoi_phuc_dung_vi_tri():
    """Huỷ ở đầu, giữa, cuối rồi hoàn tác và làm lại phải khôi phục đúng vị trí ban đầu."""
    lich = LichSac()
    for bs in ["51K-111.11", "51K-222.22", "51K-333.33"]:
        lich.dat_lich(bs)

    # Huỷ giữa rồi huỷ đầu rồi huỷ cuối
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == ["51K-333.33"]
    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == []

    # Hoàn tác ngược lại 3 lần -> đúng thứ tự ban đầu
    assert lich.hoan_tac() == "51K-333.33" and lich.ds_lich == ["51K-333.33"]
    assert lich.hoan_tac() == "51K-111.11" and lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22" and lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại huỷ phần tử giữa
    assert lich.lam_lai() == "51K-222.22" and lich.ds_lich == ["51K-111.11", "51K-333.33"]


def test_lich_thao_tac_moi_xoa_lam_lai():
    """Mọi thao tác mới thành công sau khi hoàn tác phải xóa sạch nhánh chờ làm lại; thao tác thất bại thì giữ nguyên."""
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại (đặt trùng / huỷ không có) không được xóa _lam_lai
    _kiem_tra_loi(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("51K-111.11"))
    assert lich.huy_lich("99Z-999.99") is False

    # Thao tác mới thành công -> xóa sạch _lam_lai
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
