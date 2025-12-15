import turtle
import time
import math
import random

class ToMauDoThi:
    def __init__(self, num_nodes, edges = None):
        self.num_nodes = num_nodes
        self.nodes = [chr(65 + i) for i in range(num_nodes)] #tao dinh tu dong

        self.adj_matrix = [[0] * num_nodes for _ in range(num_nodes)] #init ma tran ke (all 0)

        if edges:
            for u, v in edges:
                self.add_edge(u ,v)
        else:
            self.generate_random_edges()

        self.palette = ["Red", "Green", "Blue", "Yellow", "Orange", "Purple", "Pink", "Cyan", "Magenta", "Brown"]
        self.solution = {}  

    #them canh noi giua 2 dinh u, v
    def add_edge(self, u, v):
        self.adj_matrix[u][v] = 1
        self.adj_matrix[v][u] = 1
    
    def generate_random_edges(self):
        prob = 0.8
        for i in range(self.num_nodes):
            for j in range(i + 1, self.num_nodes):
                if random.random() < prob:
                    self.add_edge(i, j)
                    print(f"them canh giua {self.nodes[i]} va {self.nodes[j]}")

    def get_degrees(self):
        degrees = {}
        for i in range(self.num_nodes):
            degrees[self.nodes[i]] = sum(self.adj_matrix[i])
            print(f"degree cua dinh {self.nodes[i]} la {degrees[self.nodes[i]]}")
        return degrees

    def solve_welsh_powell(self):

        degrees = self.get_degrees() #lay bac cua dinh
        sorted_nodes = sorted(degrees, key=degrees.get, reverse = True) #sap xep dinh giam dan

        self.solution = {} #to mau

        for node in sorted_nodes: #kiem tra dinh ke co to mau gi?
            idx = self.nodes.index(node)

            neighbor_colors = set()
            for i in range(self.num_nodes):
                if self.adj_matrix[idx][i] == 1: #neu co canh noi voi dinh i
                    neighbor_name = self.nodes[i]
                    if neighbor_name in self.solution:
                        neighbor_colors.add(self.solution[neighbor_name])
        
            for color in self.palette:
                if color not in neighbor_colors:
                    self.solution[node] = color
                    break

        return sorted_nodes, self.solution

class GraphVisualizer:
    """
    Class xử lý GIAO DIỆN (Vẽ hình bằng Turtle)
    """
    def __init__(self, graph_logic):
        self.graph = graph_logic
        self.positions = self.calculate_positions()
        
        # Cài đặt màn hình vẽ
        self.scr = turtle.Screen()
        self.scr.title(f"Mô phỏng Tô màu Đồ thị - {self.graph.num_nodes} Đỉnh")
        self.scr.bgcolor("white")
        
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.speed(0) # Tốc độ vẽ khung nhanh nhất
        self.t.pensize(2)

    def calculate_positions(self):
        pos = {}
        radius = 220 # Bán kính vòng tròn
        angle_step = 360 / self.graph.num_nodes
        
        for i, node in enumerate(self.graph.nodes):
            # Tính góc (đổi sang radian) để xếp đều
            angle_rad = math.radians(90 - i * angle_step) 
            x = radius * math.cos(angle_rad)
            y = radius * math.sin(angle_rad)
            pos[node] = (x, y)
        return pos

    def draw_node(self, name, color="white", highlight=False):
        """Vẽ một đỉnh tròn"""
        x, y = self.positions[name]
        self.t.penup()
        self.t.goto(x, y - 25) # Căn chỉnh tâm
        self.t.pendown()
        
        fill_col = color if color else "white"
        self.t.color("black", fill_col)
        
        self.t.begin_fill()
        self.t.circle(25)
        self.t.end_fill()
        
        # Viết tên đỉnh (A, B, C...)
        self.t.penup()
        self.t.goto(x, y - 10)
        
        # Nếu màu nền tối thì chữ màu trắng cho dễ nhìn
        text_color = "white" if fill_col in ["Blue", "Red", "Green", "Purple", "Brown"] else "black"
        self.t.color(text_color)
        
        font_style = ("Arial", 14, "bold") if highlight else ("Arial", 12, "normal")
        self.t.write(name, align="center", font=font_style)

    def draw_edges(self):
        """Vẽ các đường nối giữa các đỉnh"""
        self.t.color("gray")
        for r in range(self.graph.num_nodes):
            for c in range(r + 1, self.graph.num_nodes):
                if self.graph.adj_matrix[r][c] == 1:
                    u, v = self.graph.nodes[r], self.graph.nodes[c]
                    self.t.penup()
                    self.t.goto(self.positions[u])
                    self.t.pendown()
                    self.t.goto(self.positions[v])

    def run_animation(self):
        print("\n--- BẮT ĐẦU VẼ ĐỒ THỊ ---")
        self.draw_edges()
        
        # Vẽ các đỉnh màu trắng trước
        for node in self.graph.nodes:
            self.draw_node(node)
            
        time.sleep(1) # Nghỉ 1 giây
        
        # Gọi thuật toán để lấy kết quả
        sorted_nodes, solution = self.graph.solve_welsh_powell()
        
        print("\n--- BẮT ĐẦU TÔ MÀU (WELSH-POWELL) ---")
        print(f"Thứ tự ưu tiên tô (theo bậc giảm dần): {', '.join(sorted_nodes)}")
        
        # Hiệu ứng tô màu từng đỉnh
        self.t.speed(1) # Chậm lại để thầy kịp nhìn
        for node in sorted_nodes:
            color = solution[node]
            print(f"-> Đang tô đỉnh {node}: Màu {color}")
            self.draw_node(node, color, highlight=True)
            time.sleep(0.8) # Dừng 0.8s sau mỗi lần tô
            
        print("\n=== HOÀN THÀNH ===")
        turtle.done()

def main():
    print("\n" + "="*40)
    print("THUẬT TOÁN TÔ MÀU ĐỒ THỊ (WELSH-POWELL)")
    print("="*40)
    
    try:
        print("1. Tự nhập danh sách cạnh nối (Thủ công)")
        print("2. Tự động sinh ngẫu nhiên (Demo nhanh)")
        mode = input(">> Nhập lựa chọn [1 hoặc 2]: ")
        
        n_str = input(">> Nhập số lượng đỉnh (ví dụ: 5, 8, 10): ")
        if not n_str.isdigit():
            print("Lỗi: Vui lòng nhập số nguyên!")
            return
        n = int(n_str)
        
        edges_input = []
        
        if mode == '1':
            print("\n--- Nhập danh sách cạnh ---")
            print(f"Các đỉnh được đánh số từ 0 đến {n-1} (Tương ứng A, B, C...)")
            print("Ví dụ: Nhập '0 1' để nối A với B.")
            print("Nhập 'x' hoặc 'exit' để kết thúc nhập.")
            
            while True:
                line = input("Cạnh (u v): ")
                if line.lower() in ['x', 'exit', 'quit']: break
                try:
                    parts = list(map(int, line.split()))
                    if len(parts) != 2:
                        print("Lỗi: Phải nhập đúng 2 số cách nhau bởi dấu cách!")
                        continue
                        
                    u, v = parts
                    if 0 <= u < n and 0 <= v < n:
                        edges_input.append((u, v))
                    else:
                        print(f"Lỗi: Đỉnh phải nằm trong khoảng 0 đến {n-1}")
                except ValueError:
                    print("Lỗi: Định dạng không hợp lệ!")
        
        # Khởi tạo Logic
        # Nếu chọn mode 2, edges_input rỗng, class sẽ tự random bên trong
        graph = ToMauDoThi(n, edges=edges_input if mode == '1' else None)
        
        # In ma trận kề ra console để báo cáo
        print("\n[INFO] Ma trận kề của đồ thị:")
        print("   " + "  ".join(graph.nodes))
        for i, row in enumerate(graph.adj_matrix):
            print(f"{graph.nodes[i]} {row}")
            
        # Khởi tạo Giao diện và Chạy
        app = GraphVisualizer(graph)
        app.run_animation()
        
    except Exception as e:
        print(f"\nĐã xảy ra lỗi: {e}")

if __name__ == "__main__":
    main()