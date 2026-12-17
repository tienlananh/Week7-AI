### 3.2. Mạng nơ-ron nhân tạo MLP

Mô hình MLP được xây dựng với cấu trúc gồm:
- 4 nơ-ron đầu vào, tương ứng với 4 đặc trưng của hoa Iris.
- Lớp ẩn thứ nhất gồm 16 nơ-ron.
- Lớp ẩn thứ hai gồm 8 nơ-ron.
- 3 nơ-ron đầu ra, tương ứng với 3 loài hoa.

**Kết quả thực nghiệm:**
- Accuracy: 0.956 (95,6%).
- Số mẫu dự đoán chính xác: 43/45.
- Có 2 mẫu thuộc lớp Virginica bị dự đoán nhầm sang lớp Versicolor.

### 4. So sánh kết quả

| Mô hình | Accuracy |
|---|---:|
| k-NN | 0.978 (97,8%) |
| MLP | 0.956 (95,6%) |

**Nhận xét:**

Trong lần thực nghiệm này, mô hình k-NN đạt độ chính xác cao hơn MLP (97,8% so với 95,6%).

Cả hai mô hình đều cho kết quả tốt trên bộ dữ liệu Iris. Tuy nhiên, cách thức hoạt động của chúng có sự khác biệt. k-NN phân loại dựa trên khoảng cách giữa các mẫu dữ liệu, trong khi MLP sử dụng mạng nơ-ron nhân tạo để học các mối quan hệ giữa những đặc trưng đầu vào và nhãn đầu ra.

### 5. Kết luận

Qua bài thực hành, em đã tìm hiểu và triển khai được hai phương pháp học máy là k-NN và MLP trong bài toán phân loại hoa Iris.

Thông qua quá trình thực nghiệm, em hiểu rõ hơn về cách chuẩn bị dữ liệu, huấn luyện mô hình, đưa ra dự đoán và đánh giá độ chính xác. Đồng thời, em nhận thấy việc lựa chọn mô hình cần dựa trên đặc điểm dữ liệu và kết quả thực tế thay vì mặc định mô hình phức tạp hơn sẽ luôn hoạt động tốt hơn.