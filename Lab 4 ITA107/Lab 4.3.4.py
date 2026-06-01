import random
import time
import matplotlib.pyplot as plt  


def activity_selection(activities):

    if not activities:
        return []

    
    activities.sort(key=lambda x: x[1])

   
    selected_activities = [activities[0]]
    last_end_time = activities[0][1]

    
    for i in range(1, len(activities)):
        start, end = activities[i]
       
        if start >= last_end_time:
            selected_activities.append(activities[i])
            last_end_time = end

    return selected_activities


def generate_test_data(n):
    """Tạo dữ liệu test ngẫu nhiên gồm n hành động (start, end)"""
    activities = []
    for _ in range(n):
        start = random.randint(0, 100)
        duration = random.randint(1, 20)
        end = start + duration
        activities.append((start, end))
    return activities


def benchmark_activity_selection(sizes):
   
    times = []

    print(f"{'Kích thước (n)':<15} | {'Thời gian chạy':<15}")
    print("-" * 35)

    for size in sizes:
        activities = generate_test_data(size)

        start_time = time.time()
        activity_selection(activities)
        elapsed = time.time() - start_time

        times.append(elapsed)
        print(f"{size:<15,} | {elapsed:.6f}s")

    return times


def plot_results(sizes, times):
    """Vẽ đồ thị trực quan hóa thời gian chạy (Tùy chọn)"""
    plt.figure(figsize=(8, 5))
    plt.plot(sizes, times, marker='o', linestyle='-', color='b')
    plt.title("Đánh giá hiệu năng thuật toán Activity Selection")
    plt.xlabel("Kích thước dữ liệu đầu vào (n)")
    plt.ylabel("Thời gian thực thi (Giây)")
    plt.grid(True)
    plt.show()



if __name__ == "__main__":
    print("=== BẮT ĐẦU ĐO HIỆU NĂNG THUẬT TOÁN ===")
    
    
    test_sizes = [100, 500, 1000, 5000, 10000, 50000]
    
    
    execution_times = benchmark_activity_selection(test_sizes)
    
    
    plot_results(test_sizes, execution_times)