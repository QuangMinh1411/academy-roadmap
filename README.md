# Quang Academy — Unified Software & Data Engineering Roadmap
> Website học tập tĩnh **phong cách Astro Starlight / Flexoki**. Không sử dụng framework Astro thật, không cần npm, backend hoặc API key. Chạy trên GitHub Pages, Safari/iPad và trình duyệt hiện đại.

## 1. Triển khai GitHub Pages

1. Giải nén ZIP. Bên trong là **index.html**, **assets/**, **source/**, **tests/**, **README.md** và tệp ẩn **.nojekyll**.
2. Tạo repository mới, ví dụ `unified-software-roadmap` trong tài khoản `QuangMinh1411`. Giữ ba repository cũ nếu còn dùng.
3. Upload nội dung đã giải nén vào thư mục gốc nhánh **main** (không upload ZIP nguyên trạng). **KHÔNG upload tệp tiến độ cá nhân JSON được gửi riêng**. Giữ `.nojekyll`.
4. Mở **Settings → Pages → Build and deployment**. Chọn **Deploy from a branch**, nhánh **main**, thư mục **/(root)**, nhấn **Save**.
5. Khi Pages triển khai thành công, mở địa chỉ hiển thị trong Settings → Pages. Nếu repo mang tên ví dụ ở trên, địa chỉ dự kiến là `https://quangminh1411.github.io/unified-software-roadmap/`.
6. Mở **Cài đặt & sao lưu → Nhập JSON** và chọn tệp **quang-academy-tien-do-rieng.json** gửi riêng trong chat để khôi phục tiến độ nguồn. Không sao chép tệp đó vào repository.

Có thể mở index.html trực tiếp hoặc chạy thử:
```bash
python3 -m http.server 8080
```
Mở http://localhost:8080/ từ trình duyệt. Không cần bước build khi chỉ tải trang. Tất cả liên kết nội bộ dùng hash và đường dẫn tài nguyên tương đối, phù hợp GitHub Pages repository con.

## 2. Lộ trình học hợp nhất

| Nội dung | Số lượng |
|---|---:|
| Quý / tháng học | 5 / 15 |
| Tuần | 60 |
| Ngày | 420 |
| Ngày chính / tự chọn | 300 / 120 |
| Gói thực hành hằng ngày | 840 (2 gói/ngày) |
| Bài ôn tập hằng tuần | 300 (5 bài/tuần) |
| Mini project tháng / project quý / capstone | 15 / 5 / 1 |
| Mốc nghiệm thu dự án | 84 |
| Mục cốt lõi / toàn bộ | 984 / 1.224 |
| Danh mục sách, docs và tài liệu | 51 đầu mục |

Mỗi gói gồm mục tiêu, nội dung thực hành (có thể nhiều yêu cầu nhỏ), tài liệu đọc và đầu ra/DoD. Một bài có thể thực hiện bằng mã nguồn hoặc fixture của bài khác, nếu DoD được đáp ứng. **Không cần làm lại cùng một bài chỉ vì xuất hiện ở hai nguồn.**

- **Q1 (W01–W12):** Java/Python, OOP, SQL, JDBC, CLI Library/Study Backend.
- **Q2 (W13–W24):** JavaFX, cấu trúc dữ liệu, JPA, schema, benchmark.
- **Q3 (W25–W36):** Spring REST, security, DP/graph, Redis, distributed data.
- **Q4 (W37–W48):** React/TypeScript, microservices, Kafka, storage & search.
- **Q5 (W49–W60):** Docker/CI/CD/cloud, tối ưu, AI/RAG, capstone.

Gợi ý: 5 ngày chính/tuần (khoảng 12 giờ, tùy sức học); thứ 7 và Chủ nhật là phần tự chọn/lab/bù lịch. Khối lượng thực tế phụ thuộc độ khó, các lab lớn cần thêm thời gian. 5 bài ôn tập mỗi tuần có thể chia đều cho các ngày chính. Chưa có ngày bắt đầu đã xác nhận; chọn ngày bắt đầu trong Cài đặt nếu cần. Quy ước thống nhất 4 tuần/tháng, 12 tuần/quý.

### Tái sử dụng dự án đang học

Dùng Library App ở Week 6 làm một ứng dụng xuyên suốt. Giữ interface policy, lending/return và test hiện có; bổ sung persistence qua restart, PostgreSQL/JDBC, JavaFX rồi API. Các lab thuật toán/hệ thống riêng có thể nằm trong module độc lập nhưng sử dụng bộ fixture chung khi phù hợp. Dự án tích hợp mới có 4 mốc mỗi dự án và tiêu chí nguồn mở rộng. Không suy ra trạng thái hoàn thành từ commit cũ.

## 3. Nguồn dữ liệu và nguyên tắc gộp

- **software-roadmap-starlight-flexoki.zip**: 360 lesson, 60 tuần, 19 đầu mục tài liệu.
- **database-algorithms-roadmap.zip**: 420 ngày, 840 bài, 300 ôn, 20 sách.
- **bento-docs-hub.zip**: 420 ngày, 60 tuần, 14 tháng hệ thống, 15 mục danh mục đọc, 5 quý.

Dữ liệu nguồn giữ nội dung chương trình trong `source/*.json` và hiển thị ở Đối chiếu nguồn. Các trường ghi chú riêng/tiến độ Software được tách ra JSON riêng, thay bằng trạng thái trống cho bản phát hành. Các gói bài chính được chọn và sắp xếp theo một lịch tuần, có mã nguồn đối chiếu S/A/B. Mỗi gói bài có thể gồm hai yêu cầu liên quan; tổng số gói thực hành không bằng tổng số thao tác của ba nguồn. Các bài không chọn vẫn truy cập được trong mục Đối chiếu nguồn, không bị xóa. Tiêu chí tháng/quý System/DB được liên kết theo khoảng tuần giao nhau, không giả định ranh giới giống nhau. Các chủ đề và mục đọc lấy từ dữ liệu nguồn; mục mới như tiêu đề/mốc chung được biên soạn để tích hợp, không phải trích nguyên văn giáo trình. Ấn bản tài liệu trùng được nhóm với metadata gốc; các mục riêng của tài liệu PostgreSQL vẫn được giữ. Chưa xác minh từng mục sách/trang/URL.

## 4. Tracker, di chuyển tiến độ và bảo mật

- Tiến độ cốt lõi tính trên 600 gói ngày chính, 300 ôn tuần, 84 mốc dự án; toàn bộ tính thêm 240 gói tự chọn. Tuần hoàn thành khi 10 gói chính và 5 ôn hoàn thành. Quý gồm các tuần, mini project tháng và dự án quý.
- Ghi chú, giờ thực tế, trạng thái bài và rubric năng lực được lưu bằng localStorage. Cùng URL trên hai thiết bị không tự đồng bộ. Xuất JSON định kỳ và khi chuyển máy. Safari chế độ riêng tư, xóa dữ liệu trình duyệt hoặc đổi URL có thể làm mất trạng thái.
- **Tệp riêng gửi cùng ZIP** có 8 bài Software được đánh dấu hoàn thành theo dữ liệu gốc và các trạng thái khác, ghi chú, giờ học đã xuất. Không công khai dữ liệu này. Sau khi nhập, chúng được đánh dấu đúng gói Software tương ứng. Nếu dữ liệu nguồn chỉ là mẫu, có thể đặt lại tracker sạch.
- Có thể nhập backup **Software** (`version:1, progress`), **Data & Algorithms** (`version:1, app, completed, notes`), **System/DB Bento** (`dayStatus, dayNotes, dayMinutes, mpChecks, qChecks`) và Quang Academy. Backup cũ được lưu nguyên trong bản sao hợp nhất; chỉ chuyển hoàn thành khi các ID nguồn khớp nguyên gói. Mốc dự án cũ hoặc bài tổng hợp mới chưa khớp không tự tính hoàn thành. Bản nhập hợp nhất không ghi đè trạng thái đã hoàn thành. Nếu có hai ghi chú khác nhau, giữ cả hai trong giới hạn 10.000 ký tự.
- Đánh giá năng lực (Java, Python, DSA, SQL, database internals, kiến trúc, kiểm thử, tài liệu) mặc định **chưa đánh giá**. Điểm phải dựa trên bằng chứng thực tế.
- Không upload backup cá nhân, log thật, dữ liệu cá nhân, token API, secret hoặc file cấu hình cloud chứa thông tin xác thực. Các lab chạy trên môi trường sở hữu hoặc dữ liệu giả lập. AWS/AI có thể phát sinh phí; không bắt buộc đặt dịch vụ trả phí.

## 5. Cấu trúc và cập nhật

```text
index.html
.nojekyll
.gitignore
assets/
  curriculum.js    # dữ liệu tổng hợp + dữ liệu nguồn đã bỏ tiến độ riêng
  app.js           # tracker, tìm kiếm, routing, nhập/xuất
  style.css        # Flexoki light/dark, responsive
  logo.svg
source/
  software.json
  algorithms.json
  systems.json
  build.py         # quy tắc hợp nhất, sinh lại curriculum.js
tests/
  validate.py
  app.test.cjs
```

Sau khi sửa nội dung hoặc cách ánh xạ, chạy:
```bash
python3 source/build.py
python3 tests/validate.py
node tests/app.test.cjs
```
Giữ mã ID ổn định nếu muốn tiếp tục dùng backup. Chạy lại kiểm tra sau mỗi lần cập nhật.

## 6. Kiểm thử phiên bản này

- Kiểm tra 60 tuần, 420 ngày, 840 gói ngày, 300 câu ôn, 21 dự án / 84 mốc, 1.224 ID không trùng và nguồn hợp lệ.
- Kiểm tra mô phỏng DOM toàn bộ route tuần/ngày/nguồn/dự án, tìm kiếm/lọc, checkbox, trạng thái, ghi chú và giờ học, lịch tùy chỉnh, rubric, nhập 4 định dạng JSON và bảo toàn dữ liệu.
- Kiểm tra cú pháp JS và tính toàn vẹn ZIP. Trình duyệt kiểm thử cục bộ không kết nối được; chưa kiểm tra trực quan trên Safari/iPad thật hoặc triển khai GitHub Pages thực tế.
