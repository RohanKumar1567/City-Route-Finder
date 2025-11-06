import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
import heapq

# ----------- GRAPH DATA WITH DISTANCES -----------
graph = {
    "Delhi": {"Agra": 233, "Jaipur": 281, "Lucknow": 554},
    "Agra": {"Delhi": 233, "Bhopal": 423, "Kanpur": 290},
    "Jaipur": {"Delhi": 281, "Bhopal": 596, "Ahmedabad": 674},
    "Bhopal": {"Agra": 423, "Jaipur": 596, "Mumbai": 778},
    "Lucknow": {"Delhi": 554, "Kanpur": 90},
    "Kanpur": {"Lucknow": 90, "Agra": 290},
    "Ahmedabad": {"Jaipur": 674, "Mumbai": 526},
    "Mumbai": {"Bhopal": 778, "Ahmedabad": 526}
}

# ----------- CITY COORDINATES FOR GRID VISUALIZATION -----------
city_coords = {
    "Delhi": (5, 15),
    "Agra": (9, 13),
    "Jaipur": (3, 13),
    "Lucknow": (11, 16),
    "Kanpur": (12, 14),
    "Bhopal": (8, 9),
    "Ahmedabad": (2, 7),
    "Mumbai": (6, 3)
}

# ----------------- DIJKSTRA ALGORITHM ----------------------
def dijkstra(start, goal):
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        dist, city, path = heapq.heappop(pq)

        if city == goal:
            return path, dist

        if city not in visited:
            visited.add(city)
            for neighbor, d in graph[city].items():
                heapq.heappush(pq, (dist + d, neighbor, path + [neighbor]))

    return None, None


# ----------- VISUALIZATION FUNCTION ----------------------
def show_map(path):
    plt.figure(figsize=(7, 7))
    plt.title("City Route (Shortest Path Using Dijkstra)")
    plt.grid(True)

    # Draw all city connections in gray
    for city in graph:
        for neighbor in graph[city]:
            x1, y1 = city_coords[city]
            x2, y2 = city_coords[neighbor]
            plt.plot([x1, x2], [y1, y2], 'gray', linewidth=1)

    # Highlight shortest path in red
    for i in range(len(path) - 1):
        x1, y1 = city_coords[path[i]]
        x2, y2 = city_coords[path[i + 1]]
        plt.plot([x1, x2], [y1, y2], 'red', linewidth=3)

    # Draw city points & labels
    for city, (x, y) in city_coords.items():
        plt.scatter(x, y, color='blue', s=80)
        plt.text(x + 0.2, y + 0.2, city, fontsize=10)

    plt.show()


# ---------------- GUI FUNCTION --------------------
def find_route():
    start = start_city.get()
    end = end_city.get()

    if start == "" or end == "":
        messagebox.showwarning("Warning", "Please select both cities.")
        return

    if start == end:
        messagebox.showwarning("Warning", "Start and End cannot be same.")
        return

    path, distance = dijkstra(start, end)

    if path:
        result = f"Shortest Route:\n{' → '.join(path)}\n\n📏 Total Distance: {distance} km"
        messagebox.showinfo("Route Found ✅", result)
        show_map(path)
    else:
        messagebox.showerror("Error", "No route found!")


# ---------------- GUI DESIGN ----------------
root = tk.Tk()
root.title("City Route Finder Using Dijkstra Algorithm")
root.geometry("420x320")
root.config(bg="#e8f4fa")

tk.Label(root, text=" City Route Finder", font=("Arial", 16, "bold"), bg="#e8f4fa", fg="#333").pack(pady=10)

tk.Label(root, text="Select Start City:", bg="#e8f4fa", fg="#333").pack()
start_city = ttk.Combobox(root, values=list(graph.keys()), font=("Arial", 11))
start_city.pack(pady=5)

tk.Label(root, text="Select Destination City:", bg="#e8f4fa", fg="#333").pack()
end_city = ttk.Combobox(root, values=list(graph.keys()), font=("Arial", 11))
end_city.pack(pady=5)

tk.Button(root, text="Find Shortest Route", command=find_route, bg="#90ee90", font=("Arial", 12, "bold")).pack(pady=20)

root.mainloop()
