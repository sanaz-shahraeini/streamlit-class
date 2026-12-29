import streamlit as st

st.set_page_config(
    page_title="رزومه شخصی",
    page_icon="👩‍💻",
    layout="wide"
)
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800&display=swap');

html, body, .stApp,
h1, h2, h3, h4, p, label,
[data-testid="stMarkdownContainer"] {
    font-family: 'Vazirmatn', sans-serif !important;
}

h1 {
    font-weight: 800;
}

h2, h3 {
    font-weight: 700;
}

p {
    font-weight: 400;
    line-height: 1.9;
}
    /* راست‌چین کردن صفحه */
    .stApp {
        direction: rtl;
        text-align: right;
        background: linear-gradient(
            135deg, #F0F4FF, #E0F2F1
        );
    }

    /* تنظیم عنوان‌ها و متن‌ها */
    h1, h2, h3, p {
        direction: rtl;
        text-align: right;
        color: #1E293B;
    }

    /* طراحی منوی کناری */
    [data-testid="stSidebar"] {
        background-color: #DCE7F5;
        direction: rtl;
        text-align: right;
    }

    /* گرد کردن گوشه‌های تصویر */
    [data-testid="stImage"] img {
        border-radius: 20px;
    }

    /* طراحی بخش پروژه‌ها */
    [data-testid="stExpander"] {
        background-color: #FFFFFF;
        border-radius: 12px;
    }

    /* طراحی دکمه‌ها */
    .stButton button, .stLinkButton a {
        background-color:linear-gradient(135deg, #F0F4FF, #E0F2F1);
        color: white;
        border-radius: 10px;
        border: none;
    }

</style>
""", unsafe_allow_html=True)

# Profile
col1, col2 = st.columns([1, 3])

with col1:
    st.image("profile.jpg", width=180)

with col2:
    st.title("ساناز شهرآئینی")
    st.subheader("Python Developer | AI Student")
    st.write("📍 مشهد، ایران")
    st.write("📧 s.shahraeini@gmail.com")

st.divider()

# About me
st.header("👋 درباره من")

st.write("""
دانشجوی هوش مصنوعی و علاقه‌مند به برنامه‌نویسی
پایتون، تحلیل داده و توسعه نرم‌افزار هستم.
""")

# Skills
# Sidebar
st.sidebar.header("تنظیمات رزومه")

show_skills = st.sidebar.checkbox(
    "نمایش مهارت‌ها",
    value=True
)

# Skills
skills = {
    "Python": 80,
    "Git & GitHub": 65,
    "SQL": 50,
    "Streamlit": 40
}

if show_skills:
    st.header("💻 مهارت‌های من")

    for skill, level in skills.items():
        st.write(f"{skill} - {level}%")
        st.progress(level)

# Education
st.header("🎓 تحصیلات")

st.write("کارشناسی مهندسی کامپیوتر")
st.write("دوره توسعه‌دهنده حرفه‌ای هوش مصنوعی")

# Projects
st.header("📂 پروژه‌های من")

with st.expander("پروژه فروشگاه"):
    st.write("برنامه مدیریت فروشگاه با زبان پایتون")

with st.expander("پروژه تحلیل داده"):
    st.write("ساخت داشبورد ساده تحلیل داده")

# Contact
st.header("📞 ارتباط با من")

st.write("Email: s.shahraeini@gmail.com")

st.link_button(
    "مشاهده گیت‌هاب من",
    "https://github.com/"
)

st.divider()
st.caption("طراحی شده با Python و Streamlit")



