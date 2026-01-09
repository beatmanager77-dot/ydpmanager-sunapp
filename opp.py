import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io

st.set_page_config(page_title="모바일 썸네일 생성기", page_icon="🎨")

def create_thumbnail(bg_file, title, sub_title, category, name, font_file, bg_color, opacity):
    base_img = Image.open(bg_file).convert("RGBA")
    base_img = base_img.resize((1080, 1080))
    overlay = Image.new("RGBA", base_img.size, bg_color)
    alpha = int(255 * opacity)
    overlay.putalpha(alpha)
    combined = Image.alpha_composite(base_img, overlay)
    draw = ImageDraw.Draw(combined)
    
    if font_file is not None:
        try:
            title_font = ImageFont.truetype(font_file, 100)
            sub_font = ImageFont.truetype(font_file, 60)
            small_font = ImageFont.truetype(font_file, 40)
        except:
            return None
    else:
        title_font = ImageFont.load_default()
        sub_font = ImageFont.load_default()
        small_font = ImageFont.load_default()

    W, H = combined.size
    draw.text((W/2, 150), category, font=small_font, fill="yellow", anchor="mm")
    if len(title) > 10:
        line1 = title[:10]
        line2 = title[10:]
        draw.text((W/2, H/2 - 60), line1, font=title_font, fill="white", anchor="mm")
        draw.text((W/2, H/2 + 60), line2, font=title_font, fill="white", anchor="mm")
    else:
        draw.text((W/2, H/2), title, font=title_font, fill="white", anchor="mm")
    draw.text((W/2, H/2 + 180), sub_title, font=sub_font, fill="#cccccc", anchor="mm")
    draw.text((W/2, H - 100), name, font=small_font, fill="white", anchor="mm")
    return combined

st.title("📱 나만의 썸네일 생성기")
st.markdown("PC와 스마트폰 어디서든 썸네일을 만들어보세요.")

with st.sidebar:
    st.header("⚙️ 설정")
    bg_color_hex = st.color_picker("배경 틴트 색상", "#000000")
    opacity = st.slider("배경 어둡기", 0.0, 1.0, 0.5)
    st.info("💡 한글 폰트(.ttf)를 꼭 업로드해야 글자가 안 깨집니다!")
    uploaded_font = st.file_uploader("폰트 파일 업로드 (TTF)", type=["ttf"])

col1, col2 = st.columns(2)
with col1:
    st.subheader("1. 내용 입력")
    category_text = st.text_input("카테고리", "부동산 꿀팁")
    main_title = st.text_input("메인 제목", "여기에 제목을 입력하세요")
    sub_title = st.text_input("부제목", "클릭을 부르는 썸네일 만들기")
    author_name = st.text_input("작성자", "신관철 수석매니저")
    st.subheader("2. 배경 사진 선택")
    uploaded_bg = st.file_uploader("배경 이미지 (여러 개 가능)", type=["png", "jpg", "jpeg"], accept_multiple_files=True)

if st.button("썸네일 생성하기! 🚀", type="primary"):
    if not uploaded_bg:
        st.warning("배경 이미지를 먼저 업로드해주세요!")
    elif not uploaded_font:
        st.warning("폰트 파일이 없습니다.")
    else:
        st.subheader("결과물 확인 및 다운로드")
        for img_file in uploaded_bg:
            result_img = create_thumbnail(img_file, main_title, sub_title, category_text, author_name, uploaded_font, bg_color_hex, opacity)
            if result_img:
                st.image(result_img, caption=f"결과: {img_file.name}", use_column_width=True)
                buf = io.BytesIO()
                result_img.save(buf, format="PNG")
                byte_im = buf.getvalue()
                st.download_button(label=f"📥 {img_file.name} 다운로드", data=byte_im, file_name=f"thumb_{img_file.name}.png", mime="image/png")