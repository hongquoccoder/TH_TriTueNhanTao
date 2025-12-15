import copy
from heapq import heappush, heappop

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

class Node:
    def __init__(self, parent, matrix, empty_pos, g, h): #class node de luu tru trang thai cua moi buoc di
        self.parent = parent
        self.matrix = matrix
        self.empty_pos = empty_pos #tuple (row, col)
        self.g = g #chi phi thuc te(so buoc da di)
        self.h = h #chi phi uoc luong(so vi tri sai)
        self.f = g + h #tong chi phi

    def __lt__(self, other):
        return self.f < other.f

class NPuzzleSolver:

    def __init__(self, n, initial_matrix, goal_matrix):
        self.n = n
        self.initial_matrix = initial_matrix
        self.goal_matrix = goal_matrix

    def calculate_heuristic(self, matrix):
        count = 0
        for r in range(self.n):
            for c in range(self.n):
                #neu o hien tai khac 0 va khac o dich
                if matrix[r][c] != 0 and matrix[r][c] != self.goal_matrix[r][c]:
                    count += 1
        return count

    def is_safe(self, x, y):
        return 0 <= x < self.n and 0 <= y < self.n

    def get_empty_position(self, matrix): #tim vi tri o trong (0)

        for r in range(self.n):
            for c in range(self.n):
                if matrix[r][c] == 0:
                    return (r, c)
        return None

    def print_path(self, node): #truy vet duong di den dich
        path = []
        curr = node
        while curr:
            path.append(curr)
            curr = curr.parent
        path.reverse() #reverse de in tu dau den cuoi

        print(f"\n--- TÌM THẤY ĐƯỜNG ĐI (Số bước: {len(path) - 1}) ---")
        for step, n in enumerate(path):
            print(f"Bước {step}: g={n.g}, h={n.h}, f={n.f}")
            for row in n.matrix:
                print(row)
            print("-" * 15)

    def solve(self):
        start_empty = self.get_empty_position(self.initial_matrix)
        h_start = self.calculate_heuristic(self.initial_matrix)
        
        #node goc n = 0
        root = Node(None, self.initial_matrix, start_empty, 0, h_start)
        
        #hang doi uu tien min-heap
        pq = []
        heappush(pq, root)
        
        #set de luu trang thai da xet(tranh vong lap)
        visited = set()
        visited.add(tuple(tuple(row) for row in self.initial_matrix))

        print("Đang tìm kiếm lời giải...")
        
        while pq:
            #lay node f thap nhat
            current_node = heappop(pq)

            #kiem tra dich neu h == 0 thi da den dich
            if current_node.h == 0:
                self.print_path(current_node)
                return True

            #sinh ra cac trang thai con de di chuyen o trong
            x, y = current_node.empty_pos
            
            for dx, dy in DIRECTIONS:
                nx, ny = x + dx, y + dy
                
                if self.is_safe(nx, ny):
                    #tao ma tran moi
                    new_matrix = [list(row) for row in current_node.matrix]
                    #hoan doi o trong voi o ke
                    new_matrix[x][y], new_matrix[nx][ny] = new_matrix[nx][ny], new_matrix[x][y]
                    
                    #chuyen thanh tuple de kiem tra trong visited
                    tuple_matrix = tuple(tuple(row) for row in new_matrix)
                    
                    if tuple_matrix not in visited:
                        visited.add(tuple_matrix)
                        
                        #tinh toan chi phi moi
                        new_g = current_node.g + 1
                        new_h = self.calculate_heuristic(new_matrix)
                        
                        #tao node con va them vao hang doi
                        child = Node(current_node, new_matrix, (nx, ny), new_g, new_h)
                        heappush(pq, child)
        
        print("Không tìm thấy lời giải!")
        return False

def input_matrix(n):
    print(f"Nhập ma trận ({n} dòng, các số cách nhau bởi khoảng trắng):")
    mat = []
    for i in range(n):
        while True:
            try:
                row_str = input(f"Dòng {i+1}: ").strip().split() #nhap dong, tach chuoi và chuyen thanh so nguyen
                row = [int(x) for x in row_str]
                
                if len(row) != n:
                    print(f"Lỗi: Vui lòng nhập đúng {n} số!")
                    continue
                mat.append(row)
                break
            except ValueError:
                print("Lỗi: Vui lòng chỉ nhập số nguyên.")
    return mat

if __name__ == "__main__":
    print("=== GIẢI THUẬT A* CHO BÀI TOÁN N-PUZZLE ===")
    try:
        n = int(input("Nhập kích thước N (ví dụ 3 cho 8-puzzle): "))
        
        print("\n--- NHẬP TRẠNG THÁI BẮT ĐẦU ---")
        start_state = input_matrix(n)
        
        print("\n--- NHẬP TRẠNG THÁI ĐÍCH ---")
        goal_state = input_matrix(n)

        solver = NPuzzleSolver(n, start_state, goal_state)
        solver.solve()
        
    except Exception as e:
        print(f"\nCó lỗi xảy ra: {e}")