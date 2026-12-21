from django.urls import path

from toolkit.views import home, member_a, member_b, member_c

urlpatterns = [
    path("", home.home, name="home"),
    path("tools/word-counter/", member_a.member_a, name="member_a"),
    path("tools/unit-converter/", member_b.member_b, name="member_b"),
    path("tools/password-generator/", member_c.member_c, name="member_c"),
]
