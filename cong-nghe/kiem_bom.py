"""Bài E · Kê khai thành phần AI (ML-BOM) và chấm độ đầy đủ (TODO T11–T12).

CycloneDX là chuẩn kê khai thành phần phần mềm của OWASP; từ bản 1.5 có loại thành phần ``machine-learning-model`` kèm
``modelCard``. Công cụ như cdxgen (chế độ AI/ML-BOM) hay OWASP AIBOM Generator tự điền cho mô hình công khai trên
Hugging Face. NovaLM là mô hình hư cấu của một nhà cung cấp đóng, nên không công cụ nào điền thay được: nhóm phải tự điền
``cong-nghe/novalm-mlbom.json`` từ những gì CaseCo thật sự biết (hợp đồng, nhật ký thay đổi, cấu hình, kho tri thức).

Quy tắc điền: điều gì CaseCo không có nguồn để biết thì ghi đúng chuỗi ``KHONG_RO``, không bịa. Chuỗi ``KHONG_RO`` tính là
thiếu khi chấm, và chính danh sách thiếu là kết quả đáng giá: đó là những câu phải hỏi nhà cung cấp.

    python3 cong-nghe/kiem_bom.py                         # chấm cong-nghe/novalm-mlbom.json
    python3 cong-nghe/kiem_bom.py --bom KHAC.json         # chấm một BOM khác, ví dụ BOM cdxgen sinh cho capstone (T11)"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

BOM = Path(__file__).resolve().parent / "novalm-mlbom.json"
KHONG_RO = "KHONG_RO"

# T12: tám tới mười hai đường dẫn, tổng đúng 100. Trọng số theo câu hỏi của một đơn vị ĐI THUÊ mô hình: điều gì làm CaseCo
# không kiểm soát được thay đổi, dữ liệu và rủi ro?
#   - version (15) và datasets (14) nặng nhất: không biết phiên bản thì không biết bộ kiểm thử còn đúng không (hợp đồng Điều 10
#     cho đổi mô hình "vào bất kỳ lúc nào"); không biết dữ liệu huấn luyện thì không trả lời được thiên lệch, bản quyền, và
#     dữ liệu của CaseCo có bị dùng để huấn luyện không (Điều 4 hợp đồng).
#   - technicalLimitations (12) và performanceMetrics (12): cơ sở để đặt rào chắn và ngưỡng dừng.
#   - fairnessAssessments (8), ethicalConsiderations (6): cần khi mô hình chạm khách hàng.
#   - Phần còn lại là định danh và mô tả (kiến trúc, cách huấn luyện, nhà cung cấp, người dùng, đầu vào, đầu ra) nhẹ hơn vì
#     nhìn thấy được từ hợp đồng và cách dùng.
TRONG_SO: dict[str, float] = {
    "components.0.version": 15,
    "components.0.modelCard.modelParameters.datasets": 14,
    "components.0.modelCard.considerations.technicalLimitations": 12,
    "components.0.modelCard.quantitativeAnalysis.performanceMetrics": 12,
    "components.0.modelCard.considerations.fairnessAssessments": 8,
    "components.0.modelCard.considerations.ethicalConsiderations": 6,
    "components.0.modelCard.modelParameters.architectureFamily": 5,
    "metadata.component.version": 5,
    "components.0.modelCard.modelParameters.approach.type": 4,
    "components.0.supplier.name": 4,
    "components.0.modelCard.considerations.users": 4,
    "components.0.modelCard.considerations.useCases": 3,
    "components.0.modelCard.modelParameters.task": 3,
    "components.0.modelCard.modelParameters.outputs": 3,
    "components.0.modelCard.modelParameters.inputs": 2,
}


def lay(bom, duong_dan: str):
    """Có sẵn. Lấy giá trị theo đường dẫn; không có thì trả None."""
    x = bom
    for k in duong_dan.split("."):
        if isinstance(x, list) and k.isdigit() and int(k) < len(x):
            x = x[int(k)]
        elif isinstance(x, dict) and k in x:
            x = x[k]
        else:
            return None
    return x


def co_gia_tri(x) -> bool:
    """Có sẵn. Một trường "có" khi không phải None, chuỗi rỗng, KHONG_RO, danh sách rỗng hay dict rỗng."""
    if x is None or x == "" or x == KHONG_RO:
        return False
    if isinstance(x, (list, dict)) and not x:
        return False
    return True


def diem_day_du(bom: dict, trong_so: dict[str, float] | None = None) -> tuple[float, list[str]]:
    """T12. Trả về (điểm từ 0 tới 100, danh sách đường dẫn còn thiếu theo thứ tự trọng số giảm dần).
    Điểm = tổng trọng số của các đường dẫn ``co_gia_tri``, làm tròn một chữ số. ``trong_so`` None thì dùng TRONG_SO."""
    ts = TRONG_SO if trong_so is None else trong_so
    diem = 0.0
    thieu: list[str] = []
    for duong_dan, w in ts.items():
        if co_gia_tri(lay(bom, duong_dan)):
            diem += w
        else:
            thieu.append(duong_dan)
    thieu.sort(key=lambda d: -ts[d])  # sort ổn định: cùng trọng số giữ thứ tự khai báo
    return round(diem, 1), thieu


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--bom", default=str(BOM))
    a = ap.parse_args()
    bom = json.loads(Path(a.bom).read_text(encoding="utf-8"))
    diem, thieu = diem_day_du(bom)
    print(f"Độ đầy đủ: {diem}/100")
    for d in thieu:
        print(f"  thiếu ({TRONG_SO.get(d, 0):g}) {d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
