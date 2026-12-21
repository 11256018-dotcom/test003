import math

from django.shortcuts import render

KM_PER_MILE = 1.609344

# 換算類型代碼 -> (顯示名稱, 換算函式, 輸入單位, 輸出單位)
CONVERSIONS = {
    "km_to_mi": ("公里 → 英里", lambda v: v / KM_PER_MILE, "公里", "英里"),
    "mi_to_km": ("英里 → 公里", lambda v: v * KM_PER_MILE, "英里", "公里"),
    "c_to_f": ("攝氏 → 華氏", lambda v: v * 9 / 5 + 32, "°C", "°F"),
    "f_to_c": ("華氏 → 攝氏", lambda v: (v - 32) * 5 / 9, "°F", "°C"),
}


def parse_number(raw):
    """將字串轉成有限浮點數；不合法時回傳 None。"""
    try:
        value = float(raw.strip())
    except (ValueError, AttributeError):
        return None
    return value if math.isfinite(value) else None


# 函式名稱 member_b 已被 urls.py 使用，請勿更改
def member_b(request):
    options = [(key, spec[0]) for key, spec in CONVERSIONS.items()]
    context = {"options": options, "kind": "km_to_mi", "value": ""}

    # 初次開啟（沒有任何查詢參數）：只顯示表單
    if "value" not in request.GET and "kind" not in request.GET:
        return render(request, "toolkit/member_b.html", context)

    raw = request.GET.get("value", "")
    kind = request.GET.get("kind", "")
    context["value"] = raw

    if kind not in CONVERSIONS:
        context["error"] = "請選擇有效的換算類型。"
        return render(request, "toolkit/member_b.html", context)
    context["kind"] = kind

    number = parse_number(raw)
    if number is None:
        context["error"] = "請輸入有效的數字。"
        return render(request, "toolkit/member_b.html", context)

    _, convert, unit_in, unit_out = CONVERSIONS[kind]
    result = convert(number)
    if not math.isfinite(result):
        context["error"] = "數值過大，無法換算。"
        return render(request, "toolkit/member_b.html", context)

    # 避免出現 "-0.00"
    text = f"{result:.2f}"
    if float(text) == 0:
        text = "0.00"
    context.update(result=text, unit_in=unit_in, unit_out=unit_out)
    return render(request, "toolkit/member_b.html", context)
