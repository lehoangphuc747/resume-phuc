"""Build the Vietnamese (index.html, default) and Korean (ko/index.html) pages
from src/page.html. Text is written as [[Korean||Vietnamese]].
Run: python3 build.py"""
import re, pathlib
root = pathlib.Path(__file__).parent
src = (root / "src/page.html").read_text(encoding="utf-8")
css = (root / "src/base.css").read_text(encoding="utf-8") + "\n" + (root / "src/extra.css").read_text(encoding="utf-8")
pat = re.compile(r"\[\[(.*?)\|\|(.*?)\]\]", re.S)

# Compounds and names that must stay on one line; add a term here if a line break splits it
TERMS = """Lê Hoàng Phúc|du học sinh|du học|học sinh|sinh viên|học viên|giảng viên|giáo viên|thành viên|học bổng|học tập
học vấn|học kỳ|năm học|văn hóa|khoa học|quốc tế học|quốc tế|quốc gia|đại học|thạc sĩ|cử nhân|quản trị|kinh doanh|toàn phần
hồ sơ|giấy tờ|chứng nhận|chuẩn bị|xử lý|tìm hiểu|khả năng|yêu cầu|hành chính|công việc|công tác|hỗ trợ|tư vấn|giải quyết
giải đáp|giải thích|thắc mắc|phàn nàn|trực tuyến|trực tiếp|trung tâm|vị trí|ứng tuyển|kinh nghiệm|liên quan|cơ hội
phát triển|bản thân|cộng đồng|giáo dục|thông tin|thế giới|tổng kết|tài liệu|hướng dẫn|định hướng|vận hành|ý tưởng|kế hoạch
xây dựng|hệ thống|nội dung|thuật toán|lặp lại|ngắt quãng|hội nhập|xã hội|đời sống|truy cập|lượt xem|lượt tải|cải thiện
kiểm duyệt|bài viết|quản lý|vấn đề|phiên dịch|biên dịch|dẫn chương trình|chương trình|đại biểu|thành phố|giao lưu|hợp tác
thỉnh giảng|giảng dạy|giới trẻ|nhập môn|thuyết trình|thảo luận|ra đề|chấm bài|câu hỏi|trả lời|sơ cấp|cao cấp|luyện thi
bài tập|kiểm tra|nhận xét|lịch trình|nhà hàng|đội bóng|học viện|bóng đá|phụ trách|sự kiện|tổ chức|thiết kế|ấn phẩm
bìa sách|chúc mừng|khai giảng|ngày hội|từ thiện|ca nhạc|đóng góp|tích cực|tham gia|thư ký|kịch bản|trang phục|khách hàng
thủ tục|trả phòng|nhận phòng|người nộp|hoàn cảnh|phù hợp|điện thoại|sáng tạo|không gian|thành thạo|công cụ|cá nhân
nói chung|nói riêng|tiện ích|trình duyệt|miễn phí|âm thanh|tác giả|thang điểm|hiệu lực|phó thị trưởng|lãnh sự quán
tiếng Hàn|tiếng Việt|tiếng Anh|Hàn Quốc học|Hàn Quốc|Hàn Việt|Hàn ngữ|Việt Hàn|Việt Nam|Đà Lạt|Lâm Đồng|King Sejong|Festival Hoa
Chắp cánh ước mơ|Anki Việt Nam|Claude Code|Hermes Agent
Trường Đại học Đà Lạt|Đại học Quốc gia Kangwon|Đại học Quốc gia Gyeongsang|Đại học Wonkwang|Viện King Sejong|Viện King Sejong Đà Lạt|Trường Hàn ngữ
Global Chuncheon Scholarship|tính đến|cùng bạn|thang điểm 100|교류 -|처리할 수 있습니다|11월 14일|맡고 싶습니다""".replace("\n", "|").split("|")
terms = re.compile(r"(?<!\w)(?:%s)(?: \d+(?![\d./]))?(?!\w)|(?<![\w/])\d[\d.]* (?:người|lượt|tuần|bộ)(?!\w)|(?:TOPIK|lần) \d(?!\w)"
                   % "|".join(sorted(TERMS, key=len, reverse=True)), re.I)
def glue(html):
    """Join compounds with no-break spaces, in visible text only."""
    head, body = html.split("<body", 1)
    parts = re.split(r"(<script.*?</script>|<[^>]*>)", "<body" + body, flags=re.S)
    parts[::2] = [terms.sub(lambda m: m[0].replace(" ", "\u00a0"), t) for t in parts[::2]]
    return head + "".join(parts)
assert glue("<body><p title='hồ sơ'>nộp hồ sơ</p>") == "<body><p title='hồ sơ'>nộp hồ\u00a0sơ</p>"

for lang, prefix, out in [("vi", "", "index.html"), ("ko", "../", "ko/index.html")]:
    html = pat.sub(lambda m: m.group(1) if lang == "ko" else m.group(2), src)
    assert "[[" not in html and "]]" not in html, "unbalanced marker"
    html = html.replace("{CSS}", css).replace('href="{R}"', 'href="%s"' % (prefix or "./")).replace("{R}", prefix)
    html = glue(html)
    p = root / out
    p.parent.mkdir(exist_ok=True)
    p.write_text(html, encoding="utf-8")
    print("wrote", out, len(html))
