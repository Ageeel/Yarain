"""ثوابت وأدوات مشتركة بين main.py وتصميم صفحة التفاصيل."""
import flet as ft

BLUE = "#0B3FA0"   # الأزرق المستعمل في coin_version
NAVY = "#145785"

BG, BAR, LABEL, TXT = "#EAEEF1", "#AEBDC6", "#D0D8DD", "#1F2933"
BOLD = ft.FontWeight.BOLD

OCC_TYPES = {"birth": "ولادة", "birthday": "عيد ميلاد", "engagement": "خطوبة",
             "wedding": "زواج", "graduation": "تخرج", "new_job": "وظيفة جديدة",
             "death": "وفاة", "other": "أخرى"}
MSG_TYPES = {"suggestion": "اقتراح", "correction": "تصحيح معلومة", "question": "سؤال",
             "complaint": "شكوى", "other": "أخرى"}
MARRIAGE_STATUS = {"married": "قائم", "divorced": "منتهي (طلاق)", "widowed": "ترمّل (توفي أحد الزوجين)"}
CONTACT_FIELDS = [("phone", "الهاتف"), ("wapp", "واتساب"), ("gml", "البريد (Gmail)"),
                  ("fb", "فيسبوك"), ("telg", "تيليجرام")]
CONTACT_ICONS = {"phone": ft.icons.PHONE, "wapp": ft.icons.CHAT, "gml": ft.icons.EMAIL,
                 "fb": getattr(ft.icons, "FACEBOOK", ft.icons.PUBLIC), "telg": ft.icons.SEND}


def err(ex):
    m = getattr(ex, "message", None) or str(ex)
    return str(m)[:200]


def contact_url(kind, v):
    v = v.strip()
    if kind == "phone":
        return "tel:" + v
    if kind == "wapp":
        return "https://wa.me/" + "".join(c for c in v if c.isdigit())
    if kind == "gml":
        return "mailto:" + v
    if kind == "telg":
        return v if v.startswith("http") else "https://t.me/" + v.lstrip("@")
    return v if v.startswith("http") else "https://" + v


SHADOW = ft.BoxShadow(blur_radius=12, color=ft.colors.with_opacity(0.18, ft.colors.BLACK),
                      offset=ft.Offset(0, 4))
FIELD_SHADOW = ft.BoxShadow(blur_radius=8, color=ft.colors.with_opacity(0.08, ft.colors.BLACK),
                            offset=ft.Offset(0, 2))


def bg_gradient():
    return ft.LinearGradient(begin=ft.alignment.top_center, end=ft.alignment.bottom_center,
                             colors=["#FFFFFF", "#D6E4FA"])


def _rtl(cls, *a, **kw):
    """ينشئ العنصر باتجاه يمين-يسار؛ إن لم يدعم هذا الإصدار الخاصية يعود للإنشاء العادي."""
    try:
        return cls(*a, rtl=True, **kw)
    except TypeError:
        return cls(*a, **kw)


def field(*a, **kw):
    """حقل نص بتصميم أنيق ومتناسق مع هوية التطبيق."""
    kw.setdefault("color", "black")
    kw.setdefault("border_color", "#9DB8E8")
    kw.setdefault("focused_border_color", BLUE)
    kw.setdefault("border_width", 1.2)
    kw.setdefault("focused_border_width", 2)
    kw.setdefault("cursor_color", BLUE)
    kw.setdefault("label_style", ft.TextStyle(color="#374151", weight=ft.FontWeight.W_500))
    kw.setdefault("border_radius", 16)
    kw.setdefault("filled", True)
    kw.setdefault("fill_color", "white")
    kw.setdefault("content_padding", ft.padding.symmetric(horizontal=16, vertical=14))
    kw.setdefault("text_align", ft.TextAlign.RIGHT)
    tf = _rtl(ft.TextField, *a, **kw)
    return ft.Container(tf, shadow=FIELD_SHADOW, border_radius=16)


def dd(*a, **kw):
    """قائمة منسدلة بنفس الطابع الأنيق."""
    kw.setdefault("border_radius", 16)
    kw.setdefault("filled", True)
    kw.setdefault("fill_color", "white")
    kw.setdefault("border_color", "#9DB8E8")
    kw.setdefault("focused_border_color", BLUE)
    kw.setdefault("content_padding", ft.padding.symmetric(horizontal=16, vertical=12))
    d = _rtl(ft.Dropdown, *a, **kw)
    return ft.Container(d, shadow=FIELD_SHADOW, border_radius=16)


def header(title, actions=None, back=None):
    """شريط علوي بتدرج لوني (بديل AppBar). back: دالة الرجوع أو None."""
    items = [ft.IconButton(ft.icons.ARROW_BACK, icon_color="white", on_click=back)
             if back else ft.Container(width=48),
             ft.Text(title, size=19, weight=ft.FontWeight.BOLD, color="white", expand=True,
                     text_align=ft.TextAlign.CENTER, max_lines=1,
                     overflow=ft.TextOverflow.ELLIPSIS)]
    items += list(actions) if actions else [ft.Container(width=48)]
    row = ft.Row(items, vertical_alignment=ft.CrossAxisAlignment.CENTER, spacing=0)
    safe = getattr(ft, "SafeArea", None)          # يبعد الشريط عن شريط حالة الهاتف
    inner = safe(content=row, bottom=False) if safe else ft.Container(row, padding=ft.padding.only(top=24))
    return ft.Container(
        inner, shadow=SHADOW, padding=ft.padding.symmetric(horizontal=4, vertical=4),
        gradient=ft.LinearGradient(begin=ft.alignment.center_left, end=ft.alignment.center_right,
                                   colors=[BLUE, "#2E74E0"]))


def page_view(route, title, body, actions=None, back=None, fab=None):
    return ft.View(route, [header(title, actions, back),
                           ft.Container(body, gradient=bg_gradient(), expand=True)],
                   bgcolor=BLUE, padding=0, spacing=0, floating_action_button=fab)
