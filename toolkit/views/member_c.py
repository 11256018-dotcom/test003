from django.shortcuts import render


# 函式名稱 member_c 已被 urls.py 使用，請勿更改
def member_c(request):
    context = {}
    # TODO (Member C): 在這裡讀取表單資料、計算結果並放進 context
    return render(request, "toolkit/member_c.html", context)
