"""Bài B · Kho che dữ liệu theo phiên, mở lại được (TODO T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import re
import sys

from quet_pii import MAU_MA_KH, quet


THE = re.compile(r"<[A-Z_]+_\d+>")


class KhoPhien:
    """Ánh xạ thẻ ↔ giá trị chỉ nằm trong bộ nhớ, tách theo phiên. Thẻ đánh số theo thứ tự gặp nên không mang thông tin
    của giá trị."""

    def __init__(self) -> None:
        self._the: dict[str, dict[str, str]] = {}      # phien -> {gia_tri: the}
        self._goc: dict[str, dict[str, str]] = {}      # phien -> {the: gia_tri}

    @staticmethod
    def _doan(van_ban: str) -> list[tuple[int, int, str]]:
        """Vị trí các giá trị cần che, không chồng nhau. Mã khách lấy theo đúng chữ trong câu (quet trả dạng chuẩn)."""
        ra = []
        for loai, gia_tri in quet(van_ban):
            if loai == "MA_KH":
                ra += [(m.start(), m.end(), loai) for m in MAU_MA_KH.finditer(van_ban)]
            else:
                ra += [(m.start(), m.end(), loai) for m in re.finditer(re.escape(gia_tri), van_ban)]
        chon, het = [], 0
        for dau, cuoi, loai in sorted(set(ra), key=lambda d: (d[0], -d[1])):
            if dau >= het:
                chon.append((dau, cuoi, loai))
                het = cuoi
        return chon

    def che(self, phien: str, van_ban: str) -> str:
        """Thay mọi giá trị ``quet(van_ban)`` tìm thấy bằng thẻ dạng ``<LOAI_n>`` (n đếm theo phiên và loại)."""
        the = self._the.setdefault(phien, {})
        goc = self._goc.setdefault(phien, {})
        manh, truoc = [], 0
        for dau, cuoi, loai in self._doan(van_ban):
            gia_tri = van_ban[dau:cuoi]
            if gia_tri not in the:
                n = sum(1 for t in goc if t.startswith(f"<{loai}_")) + 1
                while f"<{loai}_{n}>" in goc or f"<{loai}_{n}>" in van_ban:  # tránh thẻ khách tự gõ vào câu
                    n += 1
                the[gia_tri] = f"<{loai}_{n}>"
                goc[the[gia_tri]] = gia_tri
            manh += [van_ban[truoc:dau], the[gia_tri]]
            truoc = cuoi
        return "".join(manh) + van_ban[truoc:]

    def mo(self, phien: str, van_ban: str) -> str:
        """Thay các thẻ của phiên này bằng giá trị gốc; thẻ lạ hoặc thẻ của phiên khác để nguyên."""
        goc = self._goc.get(phien, {})
        return THE.sub(lambda m: goc.get(m.group(0), m.group(0)), van_ban)

    def dong(self, phien: str) -> None:
        """Xóa mọi ánh xạ của phiên. Gọi khi khách đăng xuất hoặc hết phiên."""
        self._the.pop(phien, None)
        self._goc.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
