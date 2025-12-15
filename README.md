# Tuyển tập Thuật toán Trí tuệ Nhân tạo (AI Algorithms Collection)

**Học phần:** Thực hành Trí tuệ nhân tạo
**Sinh viên thực hiện:** Lê Hồng Quốc  
**MSSV:** 2001230736  

Repo này chứa mã nguồn cài đặt 3 thuật toán kinh điển trong AI: **A* (A-Star)**, **K-Means Clustering**, và **Tô màu đồ thị (Graph Coloring)**. Các thuật toán được cài đặt theo phong cách Hướng đối tượng (OOP), hỗ trợ nhập liệu động (Dynamic Input) và có giao diện trực quan.

## 📂 Danh sách Project

### 1. Giải bài toán N-Puzzle bằng thuật toán A*
- **File:** `ThuatToanA-Star_BaoCao.py`
- **Mô tả:** - Giải quyết bài toán xếp hình (8-puzzle, 15-puzzle...) để đưa trạng thái ban đầu về trạng thái đích.
  - Sử dụng hàm Heuristic: Đếm số ô sai vị trí (Misplaced Tiles).
  - Cấu trúc dữ liệu: Min-Heap (Priority Queue) để tối ưu việc chọn nước đi tốt nhất ($f = g + h$).
- **Tính năng:**
  - Nhập kích thước N tùy ý (Dynamic Input).
  - Nhập ma trận bắt đầu và đích từ bàn phím.
  - In ra chi tiết từng bước di chuyển (Trace log) và các chỉ số $g, h, f$.

### 2. Phân cụm dữ liệu với K-Means Clustering
- **File:** `ThuatToan_K-Means_BaoCao.py`
- **Mô tả:** - Thuật toán học không giám sát (Unsupervised Learning) để gom nhóm dữ liệu.
  - Sử dụng thư viện `Scipy` để tính khoảng cách Euclide tối ưu tốc độ.
- **Tính năng:**
  - Tự động sinh dữ liệu mẫu (Generate Data) theo cấu hình người dùng (số điểm, số vùng).
  - Cho phép chọn số cụm K (Input K).
  - **Visualization:** Vẽ biểu đồ minh họa từng bước lặp (Step-by-step) sử dụng `Matplotlib`, giúp quan sát quá trình hội tụ của thuật toán.

### 3. Tô màu đồ thị (Graph Coloring)
- **File:** `ThuatToanToMau_BaoCao.py`
- **Mô tả:** - Giải quyết bài toán tô màu các đỉnh sao cho 2 đỉnh kề nhau không trùng màu.
  - Sử dụng giải thuật **Welsh-Powell** (Tô màu dựa trên bậc của đỉnh giảm dần).
- **Tính năng:**
  - Hai chế độ nhập: Nhập tay danh sách cạnh hoặc Tự sinh ngẫu nhiên.
  - **Visualization:** Mô phỏng quá trình tô màu bằng thư viện đồ họa `Turtle`. Có hiệu ứng hoạt hình (Animation) trực quan.

## 🛠 Yêu cầu cài đặt (Installation)

Dự án yêu cầu Python 3.x và các thư viện sau. Vui lòng cài đặt trước khi chạy:

```bash
pip install numpy matplotlib scipy