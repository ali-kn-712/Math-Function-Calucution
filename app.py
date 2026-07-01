import streamlit as st
import sympy as sp

# ۱. تنظیمات صفحه
st.set_page_config(page_title="حساب‌یار پیشرفته ریاضی", page_icon="🧮", layout="centered")

# ۲. اعمال فونت زیبای وزیر و استایل‌های ظاهری شبیه به فایل ارسالی شما
st.markdown("""
    <link href="https://cdn.jsdelivr.net/gh/rastikerdar/vazirmatn@v33.003/Vazirmatn-font-face.css" rel="stylesheet" type="text/css" />
    <style>
        html, body, [data-testid="stWidgetLabel"], .stMarkdown, p, h1, h2, h3, h4 {
            font-family: 'Vazirmatn', sans-serif !important;
        }
        .fa-text { direction: rtl; text-align: right; }
        .en-text { direction: ltr; text-align: left; }
        .card {
            background-color: rgba(241, 238, 227, 0.05);
            border: 1px dashed rgba(241, 238, 227, 0.15);
            border-radius: 12px;
            padding: 15px;
            margin-bottom: 15px;
        }
    </style>
""", unsafe_allow_html=True)

# ۳. تنظیمات زبان در منوی کناری
st.sidebar.title("⚙️ Settings / تنظیمات")
lang = st.sidebar.radio("Language / زبان:", ["فارسی", "English"])

# واژه‌نامه دو زبانه
dict_lang = {
    "فارسی": {
        "title": "🧮 کارگاه پیشرفته توابع و حسابان",
        "subtitle": "توابع هموگرافیک، رادیکالی و کسری بسازید، مشتق بگیرید و بازه‌های انتگرال را محاسبه کنید.",
        "func_setting": "۱ · تابع را بساز",
        "func_type": "نوع تابع:",
        "types": ["هموگرافیک — (ax+b)/(cx+d)", "رادیکالی با فرجه دلخواه", "گویا (کسری) / چندجمله‌ای عمومی"],
        "error_zero": "مخرج نمی‌تواند صفر باشد!",
        "under_rad": "عبارت زیر رادیکال (مثلاً: x**2 - 4):",
        "degree": "فرجه رادیکال:",
        "err_format": "فرمت عبارت وارد شده اشتباه است.",
        "general_input": "تابع خود را وارد کنید:",
        "general_help": "راهنما: برای توان از `**` استفاده کنید. (مثال: `(x**2 + 1)/(x - 2)`)",
        "formed_func": "🔍 f(x) = ",
        "calc_setting": "۲ · حسابان و محاسبات",
        "operation": "عملیات نمادین:",
        "ops": ["مشتق‌گیری کل", "انتگرال‌گیری نامعین"],
        "btn_calc": "محاسبه فرمول عمومی",
        "success_der": "✅ مشتق با موفقیت محاسبه شد:",
        "raw_der": "مشتق اولیه:",
        "simp_der": "مشتق ساده شده:",
        "success_int": "✅ انتگرال نامعین با موفقیت محاسبه شد:",
        
        # بخش‌های جدید درخواستی شما
        "advanced_calc": "۳ · محاسبات در نقطه و بازه",
        "deriv_at_point": "مشتق در نقطه (x₀)",
        "calc_deriv_pt": "محاسبه مشتق در نقطه",
        "integ_interval": "انتگرال معین در بازه [a, b]",
        "lower_bound": "حد پایین (a):",
        "upper_bound": "حد بالا (b):",
        "calc_integ_range": "محاسبه انتگرال بازه"
    },
    "English": {
        "title": "🧮 Advanced Functions & Calculus Workshop",
        "subtitle": "Build homographic, radical, and rational functions, find derivatives, and evaluate integrals over intervals.",
        "func_setting": "1 · Build the Function",
        "func_type": "Function Type:",
        "types": ["Homographic — (ax+b)/(cx+d)", "Radical with Custom Degree", "Rational / General Polynomial"],
        "error_zero": "Denominator cannot be zero!",
        "under_rad": "Expression inside radical (e.g., x**2 - 4):",
        "degree": "Radical Degree:",
        "err_format": "Invalid expression format.",
        "general_input": "Enter your function:",
        "general_help": "Help: Use `**` for power. (e.g., `(x**2 + 1)/(x - 2)`)",
        "formed_func": "🔍 f(x) = ",
        "calc_setting": "2 · Calculus & Operations",
        "operation": "Symbolic Operations:",
        "ops": ["Full Derivative", "Indefinite Integral"],
        "btn_calc": "Calculate General Formula",
        "success_der": "✅ Derivative calculated successfully:",
        "raw_der": "Raw Derivative:",
        "simp_der": "Simplified Derivative:",
        "success_int": "✅ Indefinite Integral calculated successfully:",
        
        # New sections
        "advanced_calc": "3 · Point & Interval Calculations",
        "deriv_at_point": "Derivative at a point (x₀)",
        "calc_deriv_pt": "Calculate Derivative at Point",
        "integ_interval": "Definite Integral over [a, b]",
        "lower_bound": "Lower bound (a):",
        "upper_bound": "Upper bound (b):",
        "calc_integ_range": "Calculate Integral over Range"
    }
}

t = dict_lang[lang]
dir_class = "fa-text" if lang == "فارسی" else "en-text"

# نمایش هدر اصلی
st.markdown(f'<div class="{dir_class}"><h1>{t["title"]}</h1><p style="color:gray;">{t["subtitle"]}</p></div>', unsafe_allow_html=True)

x = sp.Symbol('x')
expr = None

# --- ۱. بخش ساخت تابع ---
st.markdown(f'<div class="{dir_class}"><h2>{t["func_setting"]}</h2></div>', unsafe_allow_html=True)

with st.container(border=True):
    function_type = st.selectbox(t["func_type"], t["types"])
    
    if function_type == t["types"][0]:  # هموگرافیک
        col1, col2 = st.columns(2)
        with col1:
            a = st.number_input("a", value=1.0, step=0.5)
            b = st.number_input("b", value=2.0, step=0.5)
        with col2:
            c = st.number_input("c", value=1.0, step=0.5)
            d = st.number_input("d", value=-3.0, step=0.5)
        if c == 0 and d == 0:
            st.error(t["error_zero"])
        else:
            expr = (a*x + b) / (c*x + d)

    elif function_type == t["types"][1]:  # رادیکالی
        base_input = st.text_input(t["under_rad"], "x**2 + 1")
        degree = st.number_input(t["degree"], min_value=2, value=2, step=1)
        try:
            base_expr = sp.sympify(base_input)
            expr = base_expr**(sp.Rational(1, degree))
        except:
            st.error(t["err_format"])

    elif function_type == t["types"][2]:  # عمومی و کسری
        st.info(t["general_help"])
        user_input = st.text_input(t["general_input"], "(x**2 - 4) / (x + 2)")
        try:
            expr = sp.sympify(user_input)
        except:
            st.error(t["err_format"])

# نمایش تابع تشکیل شده
if expr is not None:
    st.markdown(f'<div class="{dir_class}"><h4>{t["formed_func"]}</h4></div>', unsafe_allow_html=True)
    st.latex(f"f(x) = {sp.latex(expr)}")

    # --- ۲. بخش فرمول‌های عمومی (مشتق و انتگرال کل) ---
    st.markdown(f'<div class="{dir_class}"><h2>{t["calc_setting"]}</h2></div>', unsafe_allow_html=True)
    with st.container(border=True):
        operation = st.radio(t["operation"], t["ops"], horizontal=True)
        if st.button(t["btn_calc"], type="primary"):
            if operation == t["ops"][0]:  # مشتق کل
                der = sp.diff(expr, x)
                simp_der = sp.simplify(der)
                st.success(t["success_der"])
                st.write(t["raw_der"])
                st.latex(sp.latex(der))
                st.write(t["simp_der"])
                st.latex(sp.latex(simp_der))
            else:  # انتگرال نامعین
                try:
                    integ = sp.integrate(expr, x)
                    st.success(t["success_int"])
                    st.latex(f"{sp.latex(integ)} + C")
                except:
                    st.error("انتگرال به فرم بسته ریاضی پیدا نشد.")

    # --- ۳. قابلیت‌های جدید: محاسبه در نقطه و انتگرال بازه ---
    st.markdown(f'<div class="{dir_class}"><h2>{t["advanced_calc"]}</h2></div>', unsafe_allow_html=True)
    
    col_a, col_b = st.columns(2)
    
    # الف) مشتق در نقطه
    with col_a:
        with st.container(border=True):
            st.markdown(f'<div class="{dir_class}"><h4>🎯 {t["deriv_at_point"]}</h4></div>', unsafe_allow_html=True)
            x0 = st.number_input("x₀ =", value=1.0, step=0.5, key="pt_x0")
            if st.button(t["calc_deriv_pt"], use_container_width=True):
                try:
                    der_expr = sp.diff(expr, x)
                    # جایگذاری مقدار عددی در مشتق
                    der_val = der_expr.subs(x, x0)
                    st.markdown(f"**f'({x0}) =**")
                    st.latex(sp.latex(der_val))
                    # نمایش مقدار اعشاری در صورت لزوم
                    if not der_val.is_number or type(der_val) != sp.Float:
                        st.caption(f"≈ {float(der_val):.4f}")
                except Exception as e:
                    st.error("امکان محاسبه مشتق در این نقطه وجود ندارد (احتمالاً نقطه خارج از دامنه است).")

    # ب) انتگرال در بازه (معین)
    with col_b:
        with st.container(border=True):
            st.markdown(f'<div class="{dir_class}"><h4>📏 {t["integ_interval"]}</h4></div>', unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            with c1:
                lower_b = st.number_input(t["lower_bound"], value=0.0, step=0.5)
            with c2:
                upper_b = st.number_input(t["upper_bound"], value=2.0, step=0.5)
                
            if st.button(t["calc_integ_range"], use_container_width=True):
                try:
                    # محاسبه انتگرال معین به صورت دقیق
                    def_integ = sp.integrate(expr, (x, lower_b, upper_b))
                    st.markdown(f"**∫_{{{lower_b}}}^{{{upper_b}}} f(x) dx =**")
                    st.latex(sp.latex(def_integ))
                    # نمایش مقدار تقریبی اعشاری مساحت زیر نمودار
                    st.caption(f"≈ {float(def_integ.evalf()):.4f}")
                except Exception as e:
                    st.error("انتگرال در این بازه همگرا نیست یا مقدار تعریف‌نشده دارد.")