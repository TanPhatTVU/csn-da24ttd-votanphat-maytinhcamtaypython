# MAY TINH CAM TAY PYTHON

import math            # Thư viện toán học
import tkinter as tk   # Thư viện thiết kế giao diện

# PHẦN 1: ĐỊNH NGHĨA VÀ THIẾT KẾ GIAO DIỆN

# 1.1. Màu sắc
BG = "#c5ccd8"            # nền cửa sổ
DISPLAY_BG = "#ffffff"    # nền màn hình
COLOR_NUM = "#ffffff"     # nút số và dấu .
COLOR_OP = "#86ade0"      # nút phep tinh
COLOR_FUNC = "#e4e8ef"    # nút hàm
COLOR_MEM = "#d3d9e4"     # nút bộ nhớ
COLOR_ANS = "#aca0e0"     # nút Ans
COLOR_EQ = "#244a80"      # nút =
COLOR_CLEAR = "#e48e8e"   # nút xóa
TEXT = "#1d222c"          # màu chữ
BORDER = "#56657f"        # viền
TEXT_DIM = "#59606e"      # chữ mờ

ERROR_FONT_SIZE = 15        # Cỡ chữ hiển thị của lỗi

# 1.2. Bố cục nút
BUTTON_ROWS = [
    ["∫", "x", "PT1", "PT2", "Ans"],
    ["MC", "MR", "M+", "M-", "|x|"],
    ["DEG", "sin", "cos", "tan", "ln"],
    ["x²", "xʸ", "√", "log", "n!"],
    ["π", "e", "(", ")", "⌫"],
    ["7", "8", "9", "÷", "AC"],
    ["4", "5", "6", "×", "±"],
    ["1", "2", "3", "−", "1/x"],
    ["0", ".", "%", "+", "="],
]


# 1.3. Hàm cài đặt màu sắc cho các nút
def button_color(label):
    if label in ("+", "−", "×", "÷"):
        return COLOR_OP
    if label == "=":
        return COLOR_EQ
    if label in ("AC", "⌫"):
        return COLOR_CLEAR
    if label == "Ans":
        return COLOR_ANS
    if label in ("∫", "x", "PT1", "PT2"):      
        return COLOR_MEM
    if label.isdigit() or label == ".":  
        return COLOR_NUM
    return COLOR_FUNC                  


def text_color(color):
    if color == COLOR_EQ:     # Nút dấu = thì chữ màu trắng
        return "white"
    return TEXT               # Còn lại các nút chữ màu tối


def darken(color, amount=20):      # Đậm màu nút khi bấm vào
    red = int(color[1:3], 16)
    green = int(color[3:5], 16)
    blue = int(color[5:7], 16)
    return "#%02x%02x%02x" % (max(0, red - amount),
                              max(0, green - amount),
                              max(0, blue - amount))


class CalculatorApp:
# 1.4. Dựng màn hình
    def build_display(self):

        # Khung màn hình hiển thị
        frame = tk.Frame(self.root, bg=DISPLAY_BG, highlightthickness=2,       
                         highlightbackground=BORDER, highlightcolor=BORDER)
        frame.grid(row=0, column=0, padx=10, pady=(10, 4), sticky="ew")

        # Thanh lịch sử
        top = tk.Frame(frame, bg=DISPLAY_BG)   
        top.pack(fill="x", pady=(4, 0))

        # Nút Lịch sử
        self.history_button = tk.Button(
            top, text="☰ Lịch sử", command=self.toggle_history, bd=0,
            font=("Arial", 9), fg=TEXT_DIM, bg=DISPLAY_BG,
            activebackground=DISPLAY_BG, activeforeground=TEXT, cursor="hand2")
        self.history_button.pack(side="left", padx=4)

        # Nhãn bộ nhớ và đơn vị đo
        self.mem_label = tk.Label(top, text="", font=("Arial", 10, "bold"),
                                  fg=COLOR_EQ, bg=DISPLAY_BG)
        self.mem_label.pack(side="left", padx=4)

        self.mode_label = tk.Label(top, text="DEG", font=("Arial", 10, "bold"),
                                   fg=COLOR_EQ, bg=DISPLAY_BG)
        self.mode_label.pack(side="right", padx=8)

        # Hiển thị dòng phép tính vừa làm
        self.prev_text = tk.StringVar()
        tk.Label(frame, textvariable=self.prev_text, width=1, anchor="e",
                 font=("Arial", 12), fg=TEXT_DIM,
                 bg=DISPLAY_BG).pack(fill="x", padx=8)

        # Hiển thị chính phần đang nhập, kết quả hoặc lỗi
        self.main_text = tk.StringVar(value="0")
        holder = tk.Frame(frame, bg=DISPLAY_BG)
        holder.pack_propagate(False)
        holder.pack(fill="x", padx=8, pady=(0, 8))
        self.main_label = tk.Label(holder, textvariable=self.main_text, width=1,
                                   anchor="e", font=("Arial", 30, "bold"),
                                   fg=TEXT, bg=DISPLAY_BG)
        self.main_label.pack(fill="both", expand=True)
        holder.config(height=self.main_label.winfo_reqheight())

    # 1.5. Dựng các nút
    def build_buttons(self):
        pad = tk.Frame(self.root, bg=BG)
        pad.grid(row=1, column=0, padx=10, pady=(4, 10))
        self.buttons = {}   
        for row_index, row in enumerate(BUTTON_ROWS):
            for col_index, label in enumerate(row):
                color = button_color(label)
                
                button = tk.Button(
                    pad, text=label, width=5, height=2,
                    command=lambda label=label: self.on_button(label),
                    font=("Arial", 13, "bold"), fg=text_color(color), bg=color,
                    activebackground=darken(color),
                    activeforeground=text_color(color),
                    relief="flat", bd=0, cursor="hand2")
                button.grid(row=row_index, column=col_index, padx=3, pady=3)
                self.buttons[label] = button

    # 1.6. Dựng khung lịch sử
    def build_history(self):
        
        self.history_frame = tk.Frame(self.root, bg=BG)
        self.history_frame.grid(row=0, column=1, rowspan=2, padx=(0, 10),
                                pady=10, sticky="ns")
        tk.Label(self.history_frame, text="Lịch sử", font=("Arial", 12, "bold"),
                 fg=TEXT, bg=BG).pack(anchor="w")

        box = tk.Frame(self.history_frame, bg=BG)
        box.pack(fill="both", expand=True)
        scrollbar = tk.Scrollbar(box)             # Thanh cuộn
        scrollbar.pack(side="right", fill="y")

        # Danh sách bộ nhớ
        self.history_list = tk.Listbox(
            box, width=38, height=18, bg=DISPLAY_BG, fg=TEXT,
            font=("Consolas", 10), bd=0, highlightthickness=0,
            selectbackground=COLOR_OP, selectforeground=TEXT,
            yscrollcommand=scrollbar.set)
        self.history_list.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.history_list.yview)

        # Lấy lại kết quả
        self.history_list.bind("<Double-Button-1>", self.recall_history)

        tk.Button(self.history_frame, text="Xóa lịch sử",
                  command=self.clear_history, bg=COLOR_FUNC, fg=TEXT,
                  relief="flat", bd=0, cursor="hand2").pack(fill="x", pady=(6, 0))
        self.history_frame.grid_remove()          # tạm ẩn đi


    # PHẦN 2: BIẾN VÀ PHƯƠNG THỨC

    # 2.1. Các giá trị cố định
    HISTORY_LIMIT = 100   # Giới hạn bộ nhớ là 100 phép tính

    # Ký tự thêm vào khi nhấn nút hàm
    INSERT_TEXT = {
        "sin": "sin(", "cos": "cos(", "tan": "tan(", "log": "log(",
        "ln": "ln(", "√": "√(", "x²": "^2", "xʸ": "^", "n!": "!",
        "|x|": "abs(",
    }
    # Xóa cụm hàm
    BACKSPACE_WHOLE = ("sin(", "cos(", "tan(", "log(", "ln(", "√(", "Ans", "abs(")
    # Phím bàn phím 
    KEY_MAP = {"-": "−", "*": "×", "/": "÷", "p": "π", "a": "Ans"}
    # Các phím được chèn y nguyên
    KEY_DIRECT = "0123456789.()+^!%ex"

    # 2.2. Khai báo biến
    def __init__(self, root):

        # Tạo cửa sổ chính, tên cửa sổ, màu và không cho phép kéo đổi kích thước
        self.root = root                   
        root.title("Máy tính cầm tay")
        root.configure(bg=BG)
        root.resizable(False, False)      

        self.engine = ExpressionEngine()   # Lớp chứa các phương thức tính toán
        self.expr = ""                     # Khởi tạo chuỗi hiển thị biểu thức đang nhập
        self.just_evaluated = False        # Kiểm tra đã bấm "=" hay chưa?
        self.memory = 0.0                  # Số lưu trong bộ nhớ
        self.history = []                  # Danh sách 100 phép tính đã thực hiện trước đó
        self.history_visible = False       # Kiểm tra khung lịch sử ẩn hay hiện
        self.font_size = 30                # Cỡ chữ
        self.wizard = None                 # Đang nhập cho ∫, PT1 hay PT2
        self.pending_x2 = None             # Nghiệm x2 đang chờ hiển thị

        # Vẽ giao diện, dựng màn hình, dựng các nút và khung lịch sử
        self.build_display()
        self.build_buttons()
        self.build_history()

        # Khi nhấn nút thì gọi phương thức của nút đó
        root.bind("<Key>", self.on_key)
        # Khi nhấn Ctrl H thì hiện khung lịch sử
        root.bind("<Control-h>", lambda event: self.toggle_history())
        self.refresh()

    # 2.3.1 Khi bấm nút thì gọi hàm chức năng của nút đó
    def on_button(self, label):
        if label == "=":
            self.equals()
        elif label == "AC":
            self.clear()
        elif label == "⌫":
            self.backspace()
        elif label == "±":
            self.negate()
        elif label == "1/x":
            self.reciprocal()
        elif label in ("DEG", "RAD"):
            self.toggle_mode()
        elif label == "MC":
            self.memory_clear()
        elif label == "MR":
            self.memory_recall()
        elif label == "M+":
            self.memory_change(+1)
        elif label == "M-":
            self.memory_change(-1)
        elif label in ("∫", "PT1", "PT2"):
            self.start_wizard(label)
        else:
            # Nếu là các hàm thì chèn giá trị của label đó, nếu không có thì chèn chính nó
            self.insert_text(self.INSERT_TEXT.get(label, label))

    # 2.3.2 Khi nhấn nút trên bàn phím thì gọi các hàm chức năng của phím đó
    def on_key(self, event):
        if event.state & 0x4:          # Nếu đang nhấn giữ phím Ctrl thì bỏ qua
            return                   
        if event.keysym in ("Return", "KP_Enter") or event.char == "=":  # Khi nhấn Enter hoặc gõ dấu "="
            self.equals()
        elif event.keysym == "BackSpace":   # Khi nhấn BackSpace
            self.backspace()
        elif event.keysym == "Escape":      # Khi nhấn Esc
            self.clear()
        elif event.char and event.char in self.KEY_DIRECT:   
            self.insert_text(event.char)
        elif event.char in self.KEY_MAP:
            self.insert_text(self.KEY_MAP[event.char])

    # 2.4. Nhập và sửa biểu thức
    def insert_text(self, text):
        if text == "x" and self.wizard is None:   # Ngoài các ô nhập thì hỏi x = ?
            self.start_x()
            return

        # Đang xem x mà bấm phép tính thì viết tiếp từ x
        if (self.wizard is not None and self.wizard["kind"] == "x" and self.expr == ""
                and self.wizard["saved"] == "" and text[0] in "+−×÷^!%"):
            self.wizard = None
            self.prev_text.set("")
            self.expr = "x"

        if self.just_evaluated:              # Đã có kết quả
            if text[0] not in "+−×÷^!%":     # Nếu các phím tiếp theo không phải các toán tử này thì tạo lại dòng hiển thị
                self.expr = ""
            self.just_evaluated = False      # Ngược lại thì cập nhật lại trạng thái dấu "=" và tính toán tiếp

        if self.expr == "" and text[0] in "+×÷^!%":
            self.expr = "Ans"
        self.expr += text              
        self.refresh()

    # Nút AC
    def clear(self):                   
        self.wizard = None
        self.pending_x2 = None
        self.expr = ""
        self.prev_text.set("")
        self.just_evaluated = False
        self.refresh()

     # Nút ⌫, Nếu là các hàm thì xóa cả cụm hàm, nếu không thì xóa ký tự cuối
    def backspace(self):              
        if self.just_evaluated:       
            self.clear()
            return
        for chunk in self.BACKSPACE_WHOLE:
            if self.expr.endswith(chunk):
                self.expr = self.expr[:-len(chunk)]   
                break                                
        else:   
            self.expr = self.expr[:-1]                
        self.refresh()

    # Nút ±
    def negate(self):                  
        if self.expr == "":
            return
        if (self.expr.startswith("−(") and self.expr.endswith(")") and self.expr.count("(") == 1):
            self.expr = self.expr[2:-1]
        else:
            self.expr = "−(" + self.expr + ")"
        self.just_evaluated = False
        self.refresh()

    # Nút 1/x
    def reciprocal(self):              
        if self.expr != "":
            self.expr = "1÷(" + self.expr + ")"
            self.just_evaluated = False
            self.refresh()

    # Đổi giữa độ (DEG) và radian (RAD)
    def toggle_mode(self):             
        self.engine.deg_mode = not self.engine.deg_mode   
        name = "DEG" if self.engine.deg_mode else "RAD"
        self.mode_label.config(text=name)                 
        self.buttons["DEG"].config(text=name)

    # 2.5. Nút "=" và thông báo lỗi
    def equals(self):
        if self.wizard is not None:          # Đang nhập cho ∫ hoặc phương trình
            self.wizard_next()
            return
        if self.pending_x2 is not None:      # Vừa hiện x1, bấm "=" để hiện x2
            x1, x2 = self.pending_x2
            self.pending_x2 = None
            if self.just_evaluated and self.expr == x1:
                self.show_result("x2 =", x2)
                return
        if self.expr == "":
            return
        # Kiểm thử lỗi
        try:
            value = self.engine.calculate(self.expr)
        except CalcError as error:     
            self.show_error(str(error))
            return
        except Exception:              
            self.show_error("Lỗi không xác định")
            return

        # Hiển thị kết quả, cập nhật lại chuỗi hiển thị, Ans, thêm phép tính lưu vào lịch sử
        result = format_number(value)
        self.prev_text.set(self.expr + " =")
        self.add_history(self.expr, result)
        self.engine.ans = value        # Lưu vào Ans
        self.expr = result             # Kết quả thành biểu thức mới
        self.just_evaluated = True
        self.refresh()

    # Hiển thị lỗi
    def show_error(self, message):
        self.prev_text.set(self.expr)
        self.main_text.set(message)
        self.set_font_size(ERROR_FONT_SIZE)  
        self.expr = ""
        self.just_evaluated = False
        if self.wizard is not None:          # Nhắc lại câu hỏi để nhập lại
            self.prev_text.set(self.wizard_prompt())

    # 2.6. Bộ nhớ M 
    def memory_change(self, sign):
        try:
            if self.expr == "":
                value = self.engine.ans
            else:
                value = self.engine.calculate(self.expr)
        except CalcError as error:
            self.show_error(str(error))
            return
        self.memory += sign * value
        self.engine.ans = value
        self.expr = format_number(value)
        self.just_evaluated = True
        self.prev_text.set("M = " + format_number(self.memory))
        self.refresh()

    def memory_clear(self):            
        self.memory = 0.0
        self.prev_text.set("M = 0")
        self.refresh()

    def memory_recall(self):           
        text = format_number(self.memory)
        if self.memory < 0:
            text = "(" + text + ")"    
        if self.just_evaluated:
            self.expr = ""
            self.just_evaluated = False
        self.expr += text
        self.refresh()

    # 2.7. Khung Lịch sử
    def toggle_history(self):         
        self.history_visible = not self.history_visible
        if self.history_visible:
            self.history_frame.grid()
            self.history_button.config(text="✕ Ẩn lịch sử")
        else:
            self.history_frame.grid_remove()
            self.history_button.config(text="☰ Lịch sử")

    # Thêm vào lịch sử
    def add_history(self, expr, result):
        self.history.append((expr, result))           
        self.history_list.insert(tk.END, expr + " = " + result)
        if len(self.history) > self.HISTORY_LIMIT:    # Nếu quá giới hạn 100 thì xóa phép tính cũ nhất
            self.history.pop(0)                      
            self.history_list.delete(0)
        self.history_list.yview_moveto(1)            

    # Sử dụng lại kết quả trong lịch sử tính toán
    def recall_history(self, event=None):             
        selected = self.history_list.curselection()   
        if selected:
            self.expr = self.history[selected[0]][1]  
            self.just_evaluated = True
            self.refresh()

    # Xóa lịch sử tính toán
    def clear_history(self):
        self.history.clear()
        self.history_list.delete(0, tk.END)

    # 2.8. Cập nhật màn hình
    # Chữ ở dòng chính càng nhiều thì cỡ chữ càng nhỏ
    def set_main_text(self, text):
        self.main_text.set(text)
        length = len(text)             
        if length <= 11:
            size = 30
        elif length <= 15:
            size = 24
        elif length <= 20:
            size = 19
        else:
            size = 15
        self.set_font_size(size)

    # Cập nhật lại cữ chữ cũ
    def set_font_size(self, size):
        if size != self.font_size:    
            self.font_size = size
            self.main_label.config(font=("Arial", size, "bold"))

    # Cập nhật lại sau mỗi thay đổi
    def refresh(self):
        self.set_main_text(self.expr if self.expr != "" else "0")
        self.mem_label.config(text="M" if self.memory != 0 else "")
        if self.wizard is not None:
            self.prev_text.set(self.wizard_prompt())
            if self.wizard["kind"] == "x" and self.expr == "" and self.engine.x_stored:
                self.set_main_text(format_number(self.engine.x_store))


    # 2.9. Tích phân và phương trình
    # Các thông số cần hỏi của từng chức năng
    WIZARD_FIELDS = {"∫": ("f(x)", "a", "b"), "PT1": ("a", "b"), "PT2": ("a", "b", "c"), "x": ("x",)}

    def start_wizard(self, kind):
        self.clear()
        self.wizard = {"kind": kind, "values": []}
        self.refresh()

    # Hỏi giá trị của biến x, nhớ lại phép tính đang nhập
    def start_x(self):
        saved = "" if self.just_evaluated else self.expr
        if saved != "" and self.engine.x_stored:   # Đang viết phép tính thì chèn x
            self.expr += "x"
            self.refresh()
            return
        self.wizard = {"kind": "x", "values": [], "saved": saved}
        self.expr = ""
        self.just_evaluated = False
        self.refresh()

    def finish_x(self, value):        # Lưu giá trị mới của x
        saved = self.wizard["saved"]
        self.engine.x_store = value
        self.engine.x_stored = True
        self.wizard = None
        self.expr = saved + "x"
        self.just_evaluated = saved == ""
        self.refresh()
        if saved == "":               # Chỉ xem x: dòng dưới hiện giá trị
            self.prev_text.set("x =")
            self.set_main_text(format_number(value))
        else:
            self.prev_text.set("x = " + format_number(value))

    def wizard_prompt(self):          # Câu hỏi hiện ở dòng chữ mờ
        if self.wizard["kind"] == "x" and self.engine.x_stored:
            return "x ="
        index = len(self.wizard["values"])
        return self.WIZARD_FIELDS[self.wizard["kind"]][index] + " = ?"

    def wizard_next(self):            # Nhận một thông số sau khi bấm "="
        kind = self.wizard["kind"]
        if self.expr == "":
            if kind == "x":           # Bấm "=" luôn thì giữ giá trị x cũ
                self.finish_x(self.engine.x_store)
            return
        values = self.wizard["values"]
        try:
            if kind == "∫" and not values:
                self.engine.check_function(self.expr)
                values.append(self.expr)
            else:
                values.append(self.engine.calculate(self.expr))
            if len(values) < len(self.WIZARD_FIELDS[kind]):
                self.expr = ""
                self.just_evaluated = False
                self.refresh()
                return
            if kind == "x":
                self.finish_x(*values)
            elif kind == "∫":
                self.finish_integral(*values)
            elif kind == "PT1":
                self.finish_linear(*values)
            else:
                self.finish_quadratic(*values)
        except CalcError as error:
            if len(values) == len(self.WIZARD_FIELDS[kind]):
                self.wizard = None
            self.show_error(str(error))
        except Exception:
            self.wizard = None
            self.show_error("Lỗi không xác định")

    def show_result(self, title, result):     # Hiện một kết quả là số
        self.wizard = None
        self.prev_text.set(title)
        self.expr = result
        self.just_evaluated = True
        self.refresh()

    def show_message(self, title, message):   # Hiện một kết quả là chữ
        self.wizard = None
        self.prev_text.set(title)
        self.expr = ""
        self.just_evaluated = False
        self.set_main_text(message)

    def finish_integral(self, f, a, b):   # Hàm gọi hàm con giải bài toán tích phân
        value = self.engine.integrate(f, a, b)
        result = format_number(value)
        title = f"∫[{format_number(a)}→{format_number(b)}] {f} dx"
        self.engine.ans = value
        self.add_history(title, result)
        self.show_result(title + " =", result)

    def finish_linear(self, a, b):     # Hàm tính phương trình bậc 1
        name = "PT1: " + format_number(a) + "x + " + format_number(b) + " = 0" 
        if a == 0:
            message = "Vô số nghiệm" if b == 0 else "Vô nghiệm"
            self.add_history(name, message)
            self.show_message(name, message)
            return
        x = -b / a + 0.0              # + 0.0 để không hiện "-0"
        self.engine.ans = x
        self.add_history(name + ": x", format_number(x))
        self.show_result("x =", format_number(x))

    def finish_quadratic(self, a, b, c):    # Hàm tính phương trình bậc 2
        if a == 0:                    # a = 0 thì thành bậc 1
            self.finish_linear(b, c)
            return
        name = "PT2: " + format_number(a) + "x^2 + " + format_number(b) + "x + " + format_number(c) +" = 0" 
        delta = b * b - 4 * a * c
        if abs(delta) <= 1e-12 * max(b * b, abs(4 * a * c)):
            delta = 0.0
        if delta < 0:
            self.add_history(name, "Vô nghiệm")
            self.show_message(name, "Vô nghiệm")
            return
        x1 = (-b + math.sqrt(delta)) / (2 * a) + 0.0
        x2 = (-b - math.sqrt(delta)) / (2 * a) + 0.0
        self.engine.ans = x1
        r1, r2 = format_number(x1), format_number(x2)
        if delta == 0:
            self.add_history(name + ": x1 = x2", r1)
            self.show_result("x1 = x2 =", r1)
            return
        self.add_history(name + ": x1", r1)
        self.add_history(name + ": x2", r2)
        self.pending_x2 = (r1, r2)
        self.show_result("x1 =", r1)


# PHẦN 3: BỘ NÃO TÍNH TOÁN VÀ CHƯƠNG TRÌNH CHÍNH

# 3.1. Lỗi và các hằng số 
class CalcError(Exception): 
    """Lỗi riêng của máy tính"""

# Các lỗi phổ biến
MSG_SYNTAX = "Biểu thức không hợp lệ"
MSG_DIV0 = "Không thể chia cho 0"
MSG_MATH = "Lỗi toán học"

FUNCTIONS = ("sin", "cos", "tan", "log", "ln", "√", "abs")   
NAMES = FUNCTIONS + ("Ans", "π", "e", "x")                 

# Độ ưu tiên các phép toán
PRECEDENCE = {"+": 1, "−": 1, "×": 2, "÷": 2, "neg": 3, "^": 4}

ALIASES = {"-": "−", "*": "×", "/": "÷"}  
DIGITS = "0123456789."

# Đổi số thành chuỗi
def format_number(value):
    if value.is_integer() and abs(value) < 1e15:
        return str(int(value))
    return f"{value:.12g}"                 


class ExpressionEngine:

    def __init__(self):
        self.deg_mode = True   
        self.ans = 0.0         
        self.x_value = None    # Giá trị của x khi tính tích phân
        self.x_store = 0.0     # Giá trị x người dùng đã lưu
        self.x_stored = False  # Đã lưu x lần nào chưa

    # Đọc dữ liệu vào
    def tokenize(self, text):
        tokens = []
        open_count = 0   
        i = 0           
        while i < len(text):
            ch = ALIASES.get(text[i], text[i])
            prev = tokens[-1][0] if tokens else None

            if ch == " ":
                i += 1

            elif ch in DIGITS:
                # Đọc trọn một số
                j = i
                while j < len(text) and text[j] in DIGITS:
                    j += 1
                # Xử lý số lớn
                if j < len(text) and text[j] == "e":
                    k = j + 1
                    if k < len(text) and text[k] in "+-":
                        k += 1
                    if k < len(text) and text[k].isdigit():
                        while k < len(text) and text[k].isdigit():
                            k += 1
                        j = k
                try:
                    number = float(text[i:j])      # Đổi chuỗi thành số thực
                except ValueError:                 
                    raise CalcError(MSG_SYNTAX)    
                self.add_implicit_multiply(tokens)
                tokens.append(("num", number))
                i = j

            elif self.name_at(text, i) is not None:
                # Tên hàm hoặc hằng số
                name = self.name_at(text, i)
                self.add_implicit_multiply(tokens)
                if name in FUNCTIONS:
                    tokens.append(("func", name))
                elif name == "π":
                    tokens.append(("num", math.pi))
                elif name == "e":
                    tokens.append(("num", math.e))
                elif name == "x":
                    x = self.x_store if self.x_value is None else self.x_value
                    tokens.append(("num", x))
                else:   # "Ans"
                    tokens.append(("num", self.ans))
                i += len(name)

            elif ch == "(":
                self.add_implicit_multiply(tokens)
                tokens.append(("lparen", "("))
                open_count += 1
                i += 1

            elif ch == ")":
                open_count -= 1
                if open_count < 0:                 # Thừa dấu ")" thì báo lỗi
                    raise CalcError(MSG_SYNTAX)
                tokens.append(("rparen", ")"))
                i += 1

            elif ch in "!%":
                # Phải đứng sau một số hoặc dấu ")"
                if prev not in ("num", "rparen", "post"):
                    raise CalcError(MSG_SYNTAX)
                tokens.append(("post", ch))
                i += 1

            elif ch in "+−×÷^":
                if prev in (None, "op", "neg", "lparen"):
                    # Đứng ở đầu hoặc sau phép tính
                    if ch == "−":
                        tokens.append(("neg", "neg"))
                    elif ch != "+":                # Dấu + thì bỏ qua
                        raise CalcError(MSG_SYNTAX)
                else:
                    tokens.append(("op", ch))
                i += 1

            else:
                raise CalcError(MSG_SYNTAX)        # Ký tự lạ

        # Tự đóng ngoặc còn thiếu
        for _ in range(open_count):
            tokens.append(("rparen", ")"))
        if not tokens:
            raise CalcError(MSG_SYNTAX)
        return tokens

    # Trả về tên hàm
    def name_at(self, text, i):
        for name in NAMES:
            if text.startswith(name, i):
                return name
        return None

    # Hàm nhân ngầm
    def add_implicit_multiply(self, tokens):
        if tokens and tokens[-1][0] in ("num", "rparen", "post"):
            tokens.append(("op", "×"))

    # Xử lý bằng thuật toán Shunting-Yard 
    def to_rpn(self, tokens):
        output = []
        stack = []
        for kind, value in tokens:
            if kind in ("num", "post"):
                output.append((kind, value))           # Thêm vào output

            elif kind in ("func", "lparen", "neg"):
                stack.append((kind, value))            # Thêm vào stack

            elif kind == "op":
                # Lấy ra trước những toán tử có độ ưu tiên cao hơn hoặc bằng
                while (stack and stack[-1][0] in ("op", "neg") and self.must_pop_first(stack[-1][1], value)):
                    output.append(stack.pop())         
                stack.append((kind, value))            # Sau đó đưa toán tử mới vào stack

            elif kind == "rparen":
                # Gặp ")": lấy ra cho đến khi thấy "("
                while stack and stack[-1][0] != "lparen":
                    output.append(stack.pop())
                if not stack:
                    raise CalcError(MSG_SYNTAX)
                stack.pop()                            # bỏ dấu "("
                if stack and stack[-1][0] == "func":
                    output.append(stack.pop())

        # Hết chuỗi token: lấy hết những gì còn trong stack
        while stack:
            top = stack.pop()
            if top[0] == "lparen":
                raise CalcError(MSG_SYNTAX)
            output.append(top)
        return output

    def must_pop_first(self, top_op, new_op):   # So sánh độ ưu tiên của 2 toán tử
        top_level = PRECEDENCE[top_op]
        new_level = PRECEDENCE[new_op]
        if new_op == "^":
            return top_level > new_level
        return top_level >= new_level

    # Tính kết quả bằng chuỗi Output
    def eval_rpn(self, rpn):
        stack = []
        try:
            for kind, value in rpn:
                if kind == "num":
                    stack.append(value)
                elif kind == "neg":
                    stack.append(-stack.pop())
                elif kind == "post":
                    stack.append(self.apply_postfix(value, stack.pop()))
                elif kind == "func":
                    stack.append(self.apply_function(value, stack.pop()))
                else:   # toán tử cần 2 số
                    b = stack.pop()    # Lấy số bên phải
                    a = stack.pop()    # Lấy số bên trái
                    stack.append(self.apply_operator(value, a, b))
        except IndexError:                        # Thiếu số -> Sai cú pháp
            raise CalcError(MSG_SYNTAX)
        except (ValueError, OverflowError):       # Căn số âm, log(0), số quá lớn
            raise CalcError(MSG_MATH)

        if len(stack) != 1:  # Trả về kết quả cuối cùng là phần tử duy nhất trong Stack
            raise CalcError(MSG_SYNTAX)
        return stack[0]

    def apply_operator(self, op, a, b):
        if op == "+":
            return a + b
        if op == "−":
            return a - b
        if op == "×":
            return a * b
        if op == "÷":
            if b == 0:
                raise CalcError(MSG_DIV0)
            return a / b
        if a == 0 and b < 0:
            raise CalcError(MSG_DIV0)
        return math.pow(a, b)

    def apply_function(self, name, x):
        angle = math.radians(x) if self.deg_mode else x
        if name == "sin":
            return math.sin(angle)
        if name == "cos":
            return math.cos(angle)
        if name == "tan":
            if self.deg_mode and x % 180 == 90:    
                raise CalcError(MSG_MATH)         
            return math.tan(angle)
        if name == "log":
            return math.log10(x)
        if name == "ln":
            return math.log(x)
        if name == "abs":
            return abs(x)
        return math.sqrt(x)                        

    def apply_postfix(self, symbol, x):
        if symbol == "%":
            return x / 100
        # Giới hạn đến 170! vì số quá lớn
        if x < 0 or x != int(x) or x > 170:
            raise CalcError(MSG_MATH)
        return float(math.factorial(int(x)))

    #  Hàm chính của bộ xử lý
    def calculate(self, text):
        tokens = self.tokenize(text)        # Xử lý chuỗi đầu vào và các lỗi thành chuỗi tokens 
        rpn = self.to_rpn(tokens)           # Xử lý bằng thuật toán Shunting-Yard
        result = self.eval_rpn(rpn)         # Tính kết quả
        if math.isinf(result) or math.isnan(result):   # Xử lý lỗi nếu số quá lớn hoặc không phải số
            raise CalcError(MSG_MATH)
        if abs(result) < 1e-12:             # Sai số gần bằng 0 thì xem là 0
            result = 0.0
        return result

    # Kiểm tra cú pháp của f(x)
    def check_function(self, f):
        self.x_value = 1.0
        try:
            self.calculate(f)
        except CalcError as error:
            if str(error) == MSG_SYNTAX:
                raise
        finally:
            self.x_value = None

    # Tính gần đúng tích phân bằng phương pháp Simpson
    def integrate(self, f, a, b, n=1000):
        h = (b - a) / n
        total = 0.0
        try:
            for i in range(n + 1):
                self.x_value = a + i * h
                weight = 1 if i in (0, n) else (4 if i % 2 else 2)
                total += weight * self.calculate(f)
        finally:
            self.x_value = None
        return round(total * h / 3, 10) + 0.0


# 3.2. Chương trình chính

if __name__ == "__main__":
    window = tk.Tk()          # Tạo cửa sổ
    CalculatorApp(window)     # Dựng máy tính trong cửa sổ đó
    window.mainloop()         # Giữ cửa sổ mở
