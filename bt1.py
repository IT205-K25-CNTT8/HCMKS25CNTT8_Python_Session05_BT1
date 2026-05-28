# Phân tích lỗi
# Vì sao báo cáo không gom dữ liệu theo từng chi nhánh?
# Trong chương trình cũ:
# Vòng lặp ngoài duyệt theo tháng
# Vòng lặp trong duyệt theo chi nhánh

# Nên dữ liệu sẽ hiển thị theo kiểu:
# Tháng 1 của tất cả chi nhánh
# Tháng 2 của tất cả chi nhánh
# Tháng 3 của tất cả chi nhánh

# Trong khi yêu cầu nghiệp vụ cần:
# Hiển thị đủ 3 tháng của Chi nhánh 1 trước
# Sau đó mới đến Chi nhánh 2
# Cuối cùng là Chi nhánh 3
# Theo yêu cầu nghiệp vụ:
# Vòng lặp ngoài nên duyệt theo gì?
# Duyệt theo chi nhánh
# Vì hệ thống cần gom dữ liệu theo từng chi nhánh.

# Vòng lặp trong nên duyệt theo gì?
# Duyệt theo tháng
# Vì mỗi chi nhánh sẽ có doanh thu của nhiều tháng.

# Sửa lỗi
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

result = ""

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):

        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

        result = result + ( f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đồng\n" )

print(result)