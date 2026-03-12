# Chương Trình Quiz Toán Học

## 1. Tổng Quan Dự Án

Repository này chứa chương trình quiz toán học chạy trên console, được viết bằng Python. Mục tiêu của hệ thống là mô phỏng môi trường luyện tập số học tương tác, trong đó các câu hỏi được tạo ra tự động và đáp án được kiểm tra ngay lập tức.

Chương trình tuân theo một chuỗi thuật toán xác định gồm năm giai đoạn chính:

1. Tạo biểu thức
2. Hiển thị câu hỏi
3. Nhận đầu vào
4. Kiểm tra tính đúng đắn
5. Cập nhật điểm số

Chuỗi này được thực thi bên trong vòng lặp trò chơi chính nằm trong hàm `play_game()`.

Chương trình sử dụng vòng lặp có giới hạn được định nghĩa như sau:

```python
for i in range(1, TOTAL_QUESTIONS + 1)
```

Mỗi lần lặp đại diện cho một vòng quiz. Thông qua vòng lặp có giới hạn này, hệ thống đảm bảo số lượng câu hỏi tối đa cố định, đồng thời duy trì luồng chương trình rõ ràng và có cấu trúc.

---

## 2. Tạo Biểu Thức Ngẫu Nhiên

Các câu hỏi toán học được tạo ra thông qua quá trình sinh số giả ngẫu nhiên có kiểm soát. Trong hàm `generate_expression()`, chương trình tạo ra ba số nguyên bằng lệnh:

```python
random.randint(0, 70)
```

Các giá trị này được lưu vào biến `a`, `b` và `c`.

Một danh sách tên `operations` chứa các mẫu biểu thức số học được biểu diễn dưới dạng chuỗi định dạng như:

```python
f"{a} + {b}"
f"{a} + {b} - {c}"
```

Chương trình sau đó chọn ngẫu nhiên một mẫu bằng lệnh:

```python
random.choice(operations)
```

Sau khi chọn mẫu biểu thức, chương trình tính toán kết quả số học bằng hàm đánh giá tích hợp:

```python
eval(expr)
```

Hàm này chuyển đổi biểu thức số học dạng văn bản thành giá trị số nguyên cụ thể. Hàm trả về cả hai phần tử: biểu thức hiển thị và đáp án đúng được xác minh nội bộ.

---

## 3. Thuật Toán Tạo Đáp Án

Sau khi tính được đáp án đúng, hệ thống tạo ra nhiều lựa chọn cho người chơi bên trong hàm `generate_choices(correct)`.

Thuật toán định nghĩa một tập hợp nhỏ các độ lệch xung quanh đáp án đúng:

```python
offsets = [-4, 0, 4, 8]
```

Danh sách các lựa chọn được tạo ra thông qua list comprehension:

```python
choices = [correct + x for x in offsets]
```

Thao tác này tạo ra bốn đáp án tiềm năng: một đáp án chính xác và ba đáp án gần đúng.

Để tránh việc ghi nhớ theo vị trí, danh sách được xáo trộn ngẫu nhiên:

```python
random.shuffle(choices)
```

Cuối cùng, chương trình xác định vị trí của đáp án đúng trong danh sách đã xáo trộn:

```python
correct_index = choices.index(correct)
```

> **Lưu ý:** Biến `correct` có nguồn gốc từ `answer = eval(expr)`. Giá trị đó được truyền vào `generate_choices(correct)`, dùng để xây dựng danh sách `choices`, và sau đó được tìm lại thông qua `choices.index(correct)`.

---

## 4. Xác Định Đáp Án Đúng

Sau khi danh sách đáp án được xáo trộn, hệ thống xác định vị trí chính xác của đáp án đúng bằng lệnh:

```python
correct_index = choices.index(correct)
```

Phương thức `index()` thực hiện tìm kiếm tuyến tính qua danh sách để tìm phần tử đầu tiên bằng với đáp án đúng. Số nguyên trả về đại diện cho chỉ số vị trí của đáp án hợp lệ.

Bằng cách lưu giá trị chỉ số này, chương trình thiết lập một tham chiếu vẫn còn hợp lệ ngay cả sau khi thứ tự danh sách thay đổi. Chỉ số được lưu này sau đó cho phép hệ thống xác định liệu lựa chọn của người chơi có tương ứng với kết quả toán học đúng hay không.

---

## 5. Xử Lý Đầu Vào và Cơ Chế Enumerate

Chương trình hiển thị các lựa chọn đáp án bằng vòng lặp sau:

```python
for idx, value in enumerate(choices):
    print(f"{letters[idx]}. {value}")
```

Hàm `enumerate()` tạo ra các cặp có thứ tự gồm một chỉ số và phần tử tương ứng từ một chuỗi.

- `idx` — vị trí số trong danh sách
- `value` — giá trị đáp án lưu tại vị trí đó

Danh sách `letters = ["A", "B", "C", "D"]` cung cấp nhãn dễ đọc cho người dùng. Kết quả hiển thị có dạng:

```
A. 14
B. 19
C. 23
D. 18
```

---

## 6. Logic Kiểm Tra Đáp Án và Tính Điểm

Sau khi hiển thị các lựa chọn, chương trình yêu cầu đầu vào từ người dùng:

```python
answer = input("Your answer (A/B/C/D): ").upper()
```

Phương thức `.upper()` đảm bảo rằng cả `"a"` và `"A"` đều được xử lý giống nhau.

Kiểm tra tính hợp lệ xảy ra thông qua:

```python
if answer not in letters:
```

Nếu đầu vào không hợp lệ, chương trình in thông báo lỗi và kết thúc vòng đó.

Nếu đầu vào hợp lệ, chương trình so sánh lựa chọn với chỉ số đáp án đúng:

```python
if letters.index(answer) == correct_index:
```

Nếu đúng, điểm số tăng lên:

```python
score += POINT_PER_QUESTION
```

Ngược lại, đáp án đúng được hiển thị và phiên chơi kết thúc.

---

## 7. Lưu Trữ Điểm Cao

Chương trình lưu điểm cao nhất qua nhiều phiên chơi bằng hệ thống tệp.

Hàm `load_hiscore()` trước tiên kiểm tra xem tệp điểm có tồn tại không:

```python
os.path.exists(HISCORE_FILE)
```

Nếu tệp không tồn tại, nó được tạo bằng context manager:

```python
with open(HISCORE_FILE, "w") as f
```

Khi đạt được điểm cao mới, `save_hiscore(score)` ghi điểm vào tệp:

```python
f.write(str(score))
```

Vì tệp văn bản lưu ký tự chứ không phải đối tượng số, điểm số phải được chuyển đổi thành chuỗi trước khi ghi.

---

## 8. Kiến Trúc Chương Trình và Luồng Điều Khiển

Toàn bộ chương trình được điều phối thông qua hàm `main()`, đóng vai trò là bộ điều khiển trung tâm. Nó chạy bên trong vòng lặp vô hạn:

```python
while True:
```

Bên trong vòng lặp này, chương trình hiển thị menu với các lựa chọn:

1. Chơi quiz
2. Xem Bảng Danh Dự
3. Đọc thông tin trò chơi
4. Thoát chương trình

Các câu lệnh điều kiện định tuyến chương trình đến hàm phù hợp:

```python
if choice == "1":
    play_game()
```

Kiến trúc mô-đun này phân tách trách nhiệm thành các hàm riêng biệt, giúp chương trình dễ hiểu, dễ bảo trì và mở rộng hơn.

---

## 9. Sơ Đồ Luồng Thuật Toán

Logic nội bộ tuân theo một pipeline dữ liệu tuần tự:

```
generate_expression()
        │
        ▼
expr (chuỗi biểu thức)
        │
        ▼
correct = eval(expr)
        │
        ▼
generate_choices(correct)
        │
        ▼
danh sách choices
        │
        ▼
random.shuffle(choices)
        │
        ▼
correct_index = choices.index(correct)
        │
        ▼
so sánh với đầu vào người dùng
```

Biểu thức `expr` được tạo ngẫu nhiên, sau đó được đánh giá bằng `eval()` để lấy đáp án số. Giá trị đó tạo ra danh sách `choices`. Sau khi xáo trộn, `correct_index` theo dõi vị trí đáp án đã di chuyển đến. Chỉ số này sau đó được so sánh với lựa chọn của người chơi.

---

## 10. Phân Tích Độ Phức Tạp

Độ phức tạp tính toán của chương trình rất nhỏ vì nó hoạt động trên các cấu trúc dữ liệu có kích thước cố định.

| Hàm | Độ phức tạp | Lý do |
|---|---|---|
| `generate_expression()` | O(1) | Số lượng thao tác cố định |
| `eval(expr)` | O(1) | Biểu thức rất ngắn |
| `[correct + x for x in offsets]` | O(n), n=4 | Thực tế là hằng số |
| `random.shuffle(choices)` | O(n), n=4 | Thực tế là hằng số |
| `choices.index(correct)` | O(n), n=4 | Thực tế là hằng số |

Vì `n = 4` luôn là hằng số, thời gian chạy thực tế mỗi câu hỏi là hằng số. Do đó tổng độ phức tạp cho toàn bộ trò chơi là:

```
O(q)   trong đó q = số lượng câu hỏi quiz
```

---

## 11. Mô Hình UML — Math Quiz Game (MH10.TX3850)

Sơ đồ UML minh họa toàn bộ luồng dữ liệu của chương trình qua năm giai đoạn liên kết với nhau: **tạo biểu thức → xây dựng lựa chọn → hiển thị → nhập liệu → kiểm tra**.

**Luồng dữ liệu** di chuyển tuyến tính: `expr → correct → choices → correct_index → đầu vào người dùng → score/hiscore`.

**Sơ đồ tuần tự** mô tả một chu kỳ câu hỏi đầy đủ: `Game` gọi `generate_expression()`, nhận `(expr, correct)`, sau đó gọi `generate_choices(correct)`, nhận `(choices, correct_index)`, hiển thị các lựa chọn qua `enumerate()`, thu thập `input A/B/C/D`, kiểm tra đáp án và cuối cùng cập nhật điểm hoặc kết thúc phiên chơi.

**Sơ đồ lớp** tổ chức chương trình thành bốn trách nhiệm: `MathQuizGame` kiểm soát luồng tổng thể, `QuestionEngine` xử lý việc tạo biểu thức và lựa chọn, `ScoreManager` quản lý lưu trữ điểm cao dựa trên tệp, và `UIHandler` quản lý hiển thị và nhập liệu. Các cấu trúc hỗ trợ bao gồm `Enum Letters {A, B, C, D}` và `List[int] choices` kích thước cố định 4 phần tử cùng với `int correct_index`.

<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/a42e0b75-3dac-4c41-b789-a02b334de92b" />
