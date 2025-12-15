import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial.distance import cdist

class KMeansClustering:
    def __init__(self, n_clusters=3, max_iters=100):
        self.n_clusters = n_clusters
        self.max_iters = max_iters
        self.centroids = None #luu tam cac cum
        self.labels = None    #luu nhan cac diem

    def _init_centroids(self, X): #khoi tao centroids ngau nhien
        idx = np.random.choice(X.shape[0], self.n_clusters, replace=False)
        return X[idx]

    def _assign_labels(self, X, centroids): #gan nhan moi diem dua vao tam gan nhat
        distances = cdist(X, centroids)
        return np.argmin(distances, axis=1) #tra ve chi so tam gan nhat

    def _update_centroids(self, X, labels): #cap nhat vi tri tam cum = tb cong cac diem
        centroids = np.zeros((self.n_clusters, X.shape[1]))
        for k in range(self.n_clusters):
            X_k = X[labels == k, :] #lay tat ca cac diem thuoc cum k
            if len(X_k) > 0: #tranh loi / 0 if cum rong
                centroids[k, :] = np.mean(X_k, axis=0)
            else:
                 #giu nguyen tam cu neu cum do khong co diem nao thuoc ve
                 pass 
        return centroids

    def _has_converged(self, old_centroids, new_centroids): #kiem tra dk stop
        return np.allclose(old_centroids, new_centroids) #so sanh chinh xac 2 tam

    def plot_step(self, X, title="K-Means Step"):
        """Vẽ biểu đồ minh họa trạng thái hiện tại"""
        plt.figure(figsize=(8, 6))
        plt.title(title)
        plt.xlabel('X')
        plt.ylabel('Y')
        
        colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k', 'orange', 'purple', 'brown']
        
        #ve tung cum
        for i in range(self.n_clusters):
            if self.labels is not None: #lay cac diem thuoc cum i
                data = X[self.labels == i]
                c = colors[i % len(colors)]
                plt.plot(data[:, 0], data[:, 1], c + '^', markersize=5, alpha=0.6, label=f'Cluster {i}')
            
            #ve tam cum
            if self.centroids is not None:
                c = colors[i % len(colors)]
                plt.plot(self.centroids[i][0], self.centroids[i][1], c + 'o', markersize=12, markeredgecolor='black', label=f'Center {i}')

        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.5)
        print(f"--> Đang hiển thị: {title}. Đóng cửa sổ đồ thị để tiếp tục...")
        plt.show()

    def fit(self, X, visualize=True): #huan luyen mo hinh chinh
        #khoi tao tam
        self.centroids = self._init_centroids(X)
        self.labels = np.zeros(X.shape[0])
        
        if visualize:
            self.plot_step(X, title="Bước 0: Khởi tạo tâm ngẫu nhiên")

        for i in range(self.max_iters):
            #gan nhan (E-step)
            self.labels = self._assign_labels(X, self.centroids)
            
            if visualize:
                self.plot_step(X, title=f"Bước {i+1}a: Gán nhãn dữ liệu")

            #cap nhat tam (M-step)
            new_centroids = self._update_centroids(X, self.labels)
            
            #kiem tra hoi tu
            if self._has_converged(self.centroids, new_centroids):
                print(f"\n=== Thuật toán hội tụ sau {i} bước lặp! ===")
                break
            
            self.centroids = new_centroids
            
            if visualize:
                self.plot_step(X, title=f"Bước {i+1}b: Cập nhật vị trí tâm")
        
        # Vẽ kết quả cuối cùng
        if visualize:
            self.plot_step(X, title="KẾT QUẢ CUỐI CÙNG")


def generate_demo_data():
    print("\n--- CẤU HÌNH DỮ LIỆU ---")
    try:
        n_samples = int(input("Nhập tổng số điểm dữ liệu (VD: 500): "))
        n_blobs = int(input("Nhập số lượng vùng dữ liệu gốc (VD: 3): "))
    except:
        print("Nhập sai! Dùng mặc định: 500 điểm, 3 vùng.")
        n_samples = 500
        n_blobs = 3

    means = np.random.randint(0, 15, size=(n_blobs, 2)) #generate cac tam ngau nhien
    cov = [[1.5, 0], [0, 1.5]] #do phan tan
    
    points_per_blob = n_samples // n_blobs
    X_list = []
    
    for i in range(n_blobs): #tao du lieu phan phoi chuan quang cac means
        blob = np.random.multivariate_normal(means[i], cov, points_per_blob)
        X_list.append(blob)
    
    X = np.concatenate(X_list, axis=0) #gop thanh ma tran lon
    return X

if __name__ == '__main__':
    print("=== THUẬT TOÁN K-MEANS CLUSTERING ===")
    
    X = generate_demo_data()
    
    print("\n--- CẤU HÌNH THUẬT TOÁN ---")
    try:
        k_input = int(input("Bạn muốn chia thành bao nhiêu cụm (K)? (VD: 3): "))
    except:
        print("Nhập sai! Dùng K=3.")
        k_input = 3

    print(f"\nĐang chạy K-Means với K={k_input}...")
    model = KMeansClustering(n_clusters=k_input)
    model.fit(X, visualize=True)
    
    print("\nĐã hoàn thành demo.")