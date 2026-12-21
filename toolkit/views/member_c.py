import secrets
import string

from django.shortcuts import render


# 函式名稱 member_c 已被 urls.py 使用，請勿更改
def member_c(request):
    context = {
        "length": "16",
        "include_lower": True,
        "include_upper": True,
        "include_number": True,
        "include_symbol": False,
    }

    if request.method == "POST":
        length_text = request.POST.get("length", "").strip()
        include_lower = request.POST.get("include_lower") == "on"
        include_upper = request.POST.get("include_upper") == "on"
        include_number = request.POST.get("include_number") == "on"
        include_symbol = request.POST.get("include_symbol") == "on"

        context.update({
            "length": length_text,
            "include_lower": include_lower,
            "include_upper": include_upper,
            "include_number": include_number,
            "include_symbol": include_symbol,
        })

        try:
            length = int(length_text)
        except (TypeError, ValueError):
            context["error"] = "請輸入 8 到 64 的整數長度。"
            return render(request, "toolkit/member_c.html", context)

        if length < 8 or length > 64:
            context["error"] = "請輸入 8 到 64 的整數長度。"
            return render(request, "toolkit/member_c.html", context)

        character_groups = []
        if include_lower:
            character_groups.append(string.ascii_lowercase)
        if include_upper:
            character_groups.append(string.ascii_uppercase)
        if include_number:
            character_groups.append(string.digits)
        if include_symbol:
            character_groups.append(string.punctuation)

        if not character_groups:
            context["error"] = "請至少勾選一種密碼字元類型。"
            return render(request, "toolkit/member_c.html", context)

        if length < len(character_groups):
            context["error"] = "密碼長度不足以包含所有勾選的字元類型。"
            return render(request, "toolkit/member_c.html", context)

        all_characters = "".join(character_groups)
        password_characters = [
            secrets.choice(character_group)
            for character_group in character_groups
        ]
        password_characters.extend(
            secrets.choice(all_characters)
            for _ in range(length - len(password_characters))
        )

        for index in range(len(password_characters) - 1, 0, -1):
            swap_index = secrets.randbelow(index + 1)
            password_characters[index], password_characters[swap_index] = (
                password_characters[swap_index],
                password_characters[index],
            )

        context["password"] = "".join(password_characters)

    return render(request, "toolkit/member_c.html", context)
