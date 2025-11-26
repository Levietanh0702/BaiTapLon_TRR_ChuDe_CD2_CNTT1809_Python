import csv
import os

class Graph:
    def __init__(self):
        self.graph = {}  # dictionary {node: [(neighbor, distance), ...]}

    # Thêm cạnh (vô hướng)
    def add_edge(self, u, v, distance):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        self.graph[u].append((v, distance))
        self.graph[v].append((u, distance))

    # DFS in từng bước, tính tổng khoảng cách
    def dfs_with_distance(self, start, visited=None, total_distance=0, parent=None):
        if visited is None:
            visited = set()
            print("\nThứ tự duyệt DFS với khoảng cách:")

        visited.add(start)

        # In khoảng cách từ parent tới current
        if parent is not None:
            for neighbor, dist in self.graph[parent]:
                if neighbor == start:
                    print(f"{parent} → {start}, d={dist} km")
                    total_distance += dist
                    break
        else:
            print(f"{start} (bắt đầu)")

        # Duyệt các neighbor
        for neighbor, dist in self.graph[start]:
            if neighbor not in visited:
                total_distance = self.dfs_with_distance(neighbor, visited, total_distance, start)

        return total_distance

# ------------------- PHẦN CHÍNH -------------------
if __name__ == "__main__":
    g = Graph()

    # Nhập file CSV
    file_name = input("Nhập tên file CSV (vd: data.csv): ").strip()
    if not os.path.exists(file_name):
        print("Không tìm thấy file CSV.")
        exit()

    # Đọc dữ liệu CSV
    try:
        with open(file_name, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            if not {'Start', 'End', 'Distance'}.issubset(reader.fieldnames):
                print("File CSV phải có các cột: Start, End, Distance")
                exit()
            for row in reader:
                u = row['Start'].strip()
                v = row['End'].strip()
                try:
                    distance = float(row['Distance'])
                except ValueError:
                    distance = 0.0
                g.add_edge(u, v, distance)
    except Exception as e:
        print("Lỗi đọc file CSV:", e)
        exit()

    # In danh sách kề
    print("\nDanh sách kề của đồ thị:")
    for key, value in g.graph.items():
        print(f"{key}: {value}")

    # Nhập đỉnh bắt đầu DFS
    start_node = input("\nNhập đỉnh bắt đầu DFS: ").strip()

    # Thực hiện DFS và tính tổng khoảng cách
    total = g.dfs_with_distance(start_node)
    print(f"\nTổng khoảng cách DFS: {total} km")
    print("\n--- Kết thúc chương trình ---")
