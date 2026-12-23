import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo khung dữ liệu (từ code Colab của bạn - kiểm tra lại chính tả tên/điểm)
data = {
    "Ho_ten": [
        "Phạm Thị Mỹ Duyên", "Bùi Đức Quốc", "Bùi Đức Bảo", "Trần Thị Hồng Vân",
        "Trần Ngọc Châu", "Đoàn Nguyễn Hoài An", "Nguyễn Thị Thanh Chúc",
        "Trần Nguyễn Bích Ngọc", "Phan Thị Kim Chi", "Phạm Quốc Sơn"
    ],
    "Chuyen_can": [9.0, 8.5, 7.5, 9.5, 6.5, 4.5, 7.0, 5.5, 8.0, 3.5],
    "Giua_ky":    [7.5, 8.3, 6.5, 9.0, 8.0, 7.8, 9.0, 5.5, 8.5, 4.5],
    "Cuoi_ky":    [8.5, 9.0, 7.6, 9.5, 7.8, 8.3, 9.5, 6.3, 8.8, 4.0],
}

df = pd.DataFrame(data)
df.index = range(1, len(df) + 1)

# 2. Tính tổng kết (20% chuyên cần + 30% giữa kỳ + 50% cuối kỳ)
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 3. Xếp hạng loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung Bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Hiển thị bảng điểm 10 sinh viên
df_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df_hien_thi)

# 4. Thống kê kết quả học tập
diem_trung_binh = df["Tong_ket"].mean()
sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = int((df["Tong_ket"] >= 5).sum())

st.subheader("Thống kê kết quả học tập")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình lớp", f"{diem_trung_binh:.2f}")
col2.metric(
    "Điểm cao nhất",
    f"{sinh_vien_cao_nhat['Tong_ket']:.2f}",
    sinh_vien_cao_nhat["Ho_ten"],
    delta_color="off"
)
col3.metric(
    "Điểm thấp nhất",
    f"{sinh_vien_thap_nhat['Tong_ket']:.2f}",
    sinh_vien_thap_nhat["Ho_ten"],
    delta_color="off"
)
col4.metric("Số sinh viên đạt", f"{so_sinh_vien_dat}/{len(df)}")

# Danh sách xổ xuống (Selectbox) xem điểm từng sinh viên
st.subheader("Tra cứu điểm sinh viên")
ten_chon = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
c2.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
c3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")
c4.metric("Tổng kết", f"{sv['Tong_ket']:.2f}")
c5.metric("Xếp loại", sv["Xep_loai"])
# 5. Biểu đồ cột tổng kết bằng Matplotlib
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(11, 6))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="#4A90E2")
ax.invert_yaxis()
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên sinh viên")
ax.set_xlim(0, 10.6)
ax.grid(axis="x", linestyle="--", alpha=0.4)

for i, v in enumerate(df["Tong_ket"]):
    ax.text(v + 0.1, i, f"{v:.2f}", va="center", fontsize=9)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Họ tên và MSSV người tạo ứng dụng (chữ nhỏ ở cuối trang)
st.divider()
st.caption("Người tạo ứng dụng: Trần Lê Bảo Chi - MSSV: 051308009096")
