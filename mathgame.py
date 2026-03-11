#===================================================================================================
# SIMPLE MATH QUIZ GAME (CONSOLE VERSION)
# USING PYTHON 3.X
#
# ĐÂY LÀ CHƯƠNG TRÌNH GAME TRẮC NGHIỆM TOÁN CHẠY TRONG CONSOLE
#
# THUẬT TOÁN TỔNG QUÁT CỦA GAME:
#
# 1. SINH SỐ NGẪU NHIÊN A,B,C
# 2. TẠO BIỂU THỨC TOÁN TỪ CÁC SỐ ĐÓ
# 3. TÍNH ĐÁP ÁN ĐÚNG
# 4. TẠO 4 LỰA CHỌN A,B,C,D
# 5. XÁO TRỘN VỊ TRÍ ĐÁP ÁN ĐỂ KHÔNG THUỘC TỦ ĐÁP ÁN
# 6. NGƯỜI CHƠI NHẬP CÂU TRẢ LỜI
# 7. NẾU ĐÚNG -> CỘNG ĐIỂM
# 8. NẾU SAI -> KẾT THÚC GAME
#
# Note: Các khái niệm sau trong python quan trọng xuất hiện:
#
# random       -> sinh số ngẫu nhiên
# function     -> khối lệnh tái sử dụng
# list         -> danh sách dữ liệu
# with         -> mở tài nguyên an toàn
# as           -> đặt tên bí danh tạm thời cho object
# index(idx)   -> vị trí phần tử trong list
# loop         -> vòng lặp
# condition    -> kiểm tra điều kiện
#
#
#===================================================================================================

"""
chúng ta sẽ nhập các thư viện cần thiết bằng import
import random => lib sinh số ngẫu nhiên
inport os => lib làm việc với hệ điều hanh (file, folder...)
import time => lib để xử lý các tác vụ liên quan đến thời gian hệ thống và hiệu suất mã nguồn
"""

import time
import os
import random

# constants (biến hằng)
# new convention: để chứng minh biến đó mang giá trị không thay đổi,
# thì nên viết biến bằng chữ IN HOA (CAPS LOCKED)

TOTAL_QUESTIONS = 60
POINT_PER_QUESTION = 5
HISCORE_FILE = "hiscore.txt"

#=================================================================================================
#FUNCTION: load_hiscore
#
#function = khối code có thể gọi lại nhiều lần
#
#nhiệm vụ của hàm này cho game:
# là đọc được điểm cao nhất từ file
#
# nếu file chưa tồn tại thì tạo file mới
#
#=================================================================================================

def load_hiscore():
     # os.path.exists()
     # KIỂM TRA FILE CÓ TỒN TẠI HAY KHÔNG

     if not os.path.exists(HISCORE_FILE):
          # with = context manager
          # dùng để mở tài nguyên (file, network...)
          # Python sẽ tự đóng file khi ra khỏi block

          # as = đặt tên cho object vừa mở
          # ở đây file object được đặt tên ví dụ là "f"

          with open(HISCORE_FILE, "w") as f: #"w": mang tính file mode, có nghĩa là write (ghi file)

               f.write("0") #write() ghi dữ liệu vào file

          return 0

     # nếu file đã tồn tại thì đọc dữ liệu

     with open(HISCORE_FILE, "r") as f: #"r" có nghĩa là read file
          # read() đọc nội dung file
          # int() chuyển string thành số nguyên

          return int(f.read())

#=================================================================================================
# FUNCTION: save_hiscore
#
# ghi điểm mới vào file
#
#=================================================================================================

def save_hiscore(score):

     with open(HISCORE_FILE, "w") as f:

          # str() chuyển số -> string
          f.write(str(score))
     #note trước các kí hiệu để học:
     #r: read: đọc file
     #w: write: ghi mới, xóa cũ
     #a: append: ghi thêm vào cuối file
     #x: tạo file mới, lỗi nếu file đã tồn tại

#=================================================================================================
# FUNCTION: generate_expression
#
# thuật toán sinh biểu thức toán học
#
# Đây là phần giống AI generator đơn giản:
# chương trình tự tạo dữ liệu mới mỗi lần chạy
#
# steps:
# 1. random a,b,c
# 2. tạo list biểu thức
# 3. random chọn biểu thức
# 4. tính kết quả
#=================================================================================================

def generate_expression():

     # random.randint(a,b)
     # sinh số nguyên ngẫu nhiên trong khoảng 0 tới 70
     a = random.randint(0, 70)
     b = random.randint(0, 70)
     c = random.randint(0, 70)

     # list = cấu trúc dữ liệu chứa nhiều phần tử

     operations = [
          f"{a} + {b}",
          f"{a} - {b}",
          f"{a} + {b} + {c}",
          f"{a} + {b} - {c}",
          f"{a} - {b} + {c}"
     ]

     # random.choice()
     # lệnh mới học: để chọn 1 phần tử trong list (ừ cái này mới thiệt đéo giỡn)

     expr = random.choice(operations)
     #chép phạt 10 lần x 2 line loop , lần đầu tiên cho nhớ
     """
     random.choice() ; random.choice()
     random.choice() ; random.choice()
     random.choice() ; random.choice()
     random.choice() ; random.choice()
     random.choice() ; random.choice()
     random.choice() ; random.choice()
     random.choice() ; random.choice()
     random.choice() ; random.choice()
     random.choice() ; random.choice()
     random.choice() ; random.choice()
     """

     #new solve: eval(): hàm để tính giá trị biểu thức string

     answer = eval(expr)
     # cuối cùng, sau khi tính xong, trả về kết quả cho nơi gọi hàm
     return expr, answer

#end function


#====================================================================================================
#FUNCTION: generation_choices
#
# tạo đáp án A,B,C,D
#
# concept (ý tưởng/  khái niệm)
# correct answer + offsets:
# => tạo ra các đáp án đúng cộng với đáp án sai số gần nhất
#
# tạo biến offsets giúp tạo ra đáp án sai nhưng gần đúng
#
#====================================================================================================

def generate_choices(correct):

     offsets = [-4, 0, 4, 8]

     #list comprehension
     #TẠO LIST MỚI TỪ LIST CŨ

     choices = [correct + x for x in offsets]
     #như đã nói nó là lis comprehension, câu này có thể được hiểu theo cách nào:
     #là tạo ra danh sách các đáp án bằng cách lấy đáp án đúng cộng với từng giá trị offsets/chênh lệch
     #kết quả ra là 4 số
     #(correct-4, correct, correct+4, correct+8) để làm các lựa chọn là A,B,C,D
     #câu này có thể hiểu theo cách câu lệnh gốc như sau
     #choices = []
     #for x in offsets:
     #     choices.append(correct + x)
     # {end}

     #random.shuffle()
     #xóa trộn thứ tự phần tử trong list (shuffle: xoay cho ngẫu nhiên)

     random.shuffle(choices)

     #list.index()
     #tìm vị trí của phần tử trong list

     correct_index = choices.index(correct)

     #hàm này vẫn nhắm đến cái chính là: choices (biến để chọn) và correct_index (chỉ số đúng, tức đáp án đúng)
     return choices, correct_index


#====================================================================================================
#FUNCTION: show_hall_of_fame
#
#nơi để hiển thị bảng điểm cao
#====================================================================================================

def show_hall_of_fame():

     hiscore = load_hiscore()

     print(end="\n")
     print("=[ HALL OF FAME ]===============")
     print(f"|| Highest Score: {hiscore:3}  ||") #nhắc lại: {tên biến:{k}} -> được in ra giá trị số với độ rộng tới thiệu là k kí tự
     print("================================")
     print(end="\n")

#======================================================================================================
#FUNCTION: about_game
#
#hiển thị thông tin về game
#sau khi đọc xong, người chơi chỉ cần nhấn Enter để quay v menu
#======================================================================================================
def about_game():

     print(end="\n")
     print("Game của J4N3 (thuộc bơi John Nguyen)\n")
     print("Version: MH10.TX3850")
     print("Release 2026 game")

     #input() dùng để tạm dừng chương trình (ko chỉ là mỗi việc nhập đâu)
     #người chơi nhấn enter để quya lại menu

     input()

#=========================================================================
# FUNCTION: play_game
#
# Đây là game loop chính
#
# pattern của game trắc nghiệm toán (và các game tương tự dạng này sẽ như sau)
#
#generate -> show -> input -> check -> update
#
#=========================================================================

def play_game():

     score = 0
     hiscore = load_hiscore()

     #for-loop -> lặp quay một dãy số

     for i in range(1, TOTAL_QUESTIONS + 1):
          #tạo câu hỏi
          expr, correct = generate_expression()

          #tạo đáp án
          choices, correct_index = generate_choices(correct)
          #biến này có quan hệ theo chuỗi dây truyền (đến tôi dev còn chưa chắc hiểu)
          # correct = đáp án đúng
          # choices = danh sách 4 đáp án (đã bị shuffle)
          # correct_index = vị trí của đáp án đúng trong list choices
          #-------------------------------------------


          print(f"\nQuestion {i}")
          print(f"Solve: {expr}")

          # list chứa nhãn A,B,C,D

          letters = ["A", "B", "C", "D"]

          #enumerate()
          #trả về (index,value)

          #idx = index( vị trí); value = giá trị
          # enumerate() trả về từng cặp (index, value) của list
          # idx là vị trí phần tử (0,1,2,3...)
          # value là giá trị thật của phần tử trong list choices
          # enum có nghĩa là tập hợp các giá trị cố định đã được đặt tên.

          for idx, value in enumerate(choices):

               print(f"{letters[idx]}. {value}")
          #input()
          #nhận dữ liệu từ người dùng

          answer = input("Your answer (A/B/C/D): ").upper()
          #lệnh upper() => chuyển chữ thường thành chữ UPPERCASE / CAPS LOCKED

          if answer not in letters: #kiểm tra đúng sai, nếu nhập ko phù hợp thì...
               print("Invalid input!")
               break

          #kiểm tra đúng sai (normal mode)
          if letters.index(answer) == correct_index:

               score += POINT_PER_QUESTION
               print("Correct! Score:", score)
               time.sleep(2)

          else:
               print("Wrong!")
               print("Correct answer was:", choices[correct_index])
               time.sleep(2)
               break

     print("\nGameOver.")
     print("Final score: ", score)

     # cập nhật hiscore nếu cần
     if score > hiscore:

          print("NEW HISCORE!")
          save_hiscore(score)

#=======================================================================#
#FUNCTION:main
#
#menu chính của chương trình
#=======================================================================#

def main():

     while True:

          print("\n")
          print("==========[MATH QUIZ GAME]==========")
          print("1.         Play Game                ")
          print("2.         Hall Of Fame             ")
          print("3.         About Game               ")
          print("4.         Quit                     ")
          print("====================================")
          choice = input("Select: ")
          if choice == "1":
               play_game()
          elif choice == "2":
               show_hall_of_fame()
          elif choice == "3":
               about_game()
          elif choice == "4":
               break

          else:

               print("Invalid choice")

#chạy chương trình
main()



"""
NHẮC LẠI CHUỖI DÂY CHUYỀN XẢY RA NHƯ SAU:
               generate_expression()
                    ↓
                 correct
                    ↓
               generate_choices(correct)
                    ↓
               choices
                    ↓
               random.shuffle
                    ↓           
               correct_index = choices.index(correct)
                    ↓
               print choices thành A B C D
                    ↓
               user nhập A/B/C/D
                    ↓
               letters.index(answer)
                    ↓
               so sánh với correct_index
                    ↓
               đúng hoặc sai
     """





