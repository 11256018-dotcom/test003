from django.shortcuts import render


def count_text(text):
    """回傳字元數（含/不含空白）、單字數與行數。"""
    return {
        "characters": len(text),
        "characters_no_spaces": sum(1 for char in text if not char.isspace()),
        "words": len(text.split()),
        "lines": len(text.splitlines()),
    }


# 函式名稱 member_a 已被 urls.py 使用，請勿更改
def member_a(request):
    context = {"text": ""}

    # 初次開啟：只顯示空白表單
    if request.method != "POST":
        return render(request, "toolkit/member_a.html", context)

    text = request.POST.get("text", "")
    context["text"] = text

    # 空白或只有空白的輸入：保留原輸入並顯示提示
    if not text.strip():
        context["notice"] = "請先輸入文字，再按下統計。"
        return render(request, "toolkit/member_a.html", context)

    context["stats"] = count_text(text)
    return render(request, "toolkit/member_a.html", context)
