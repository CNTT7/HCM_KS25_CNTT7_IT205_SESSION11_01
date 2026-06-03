# Tuple product_info ban đầu có bao nhiêu phần tử?
# có 4 phân tử

# Phần tử "SP001" đang nằm ở index nào?
# phần tử thứ nhất index[0]

# Vì sao dòng sau lấy sai mã sản phẩm?
# vì lấy sai index


# Phần tử "Áo polo nam" đang nằm ở index nào?
# in dex 1

# Vì sao dòng sau lấy sai tên sản phẩm?
# vì lấy sai index

# Vì sao dòng sau gây lỗi?
# viết sai hàm 
# Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
# count = len(tuple)

# Vì sao dòng sau không hợp lệ?
# product_info[3] = 279000
# vì trong tuple không cho phép gắn lại 
# Tuple có cho phép sửa trực tiếp phần tử không?
# không cho phép sửa trực tiếp phần tử

# Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
# tạo 1 tuple mới hoặc tạo 1 biến lưu giá trị của giá mới 

# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
price_new = 279000

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", price_new)