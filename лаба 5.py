import timeit
from itertools import permutations

attractions_info = {
    "Музей": {"time": 3, "popularity": 8},
    "Парк": {"time": 2, "popularity": 6},
    "Замок": {"time": 5, "popularity": 9},
    "Театр": {"time": 2, "popularity": 7}
}
attractions = list(attractions_info.keys())

def algo(arr):
    res = []
    def backtrack(start):
        if start == len(arr):
            res.append(arr.copy())
            return
        for i in range(start, len(arr)):
            arr[start], arr[i] = arr[i], arr[start]
            backtrack(start + 1)
            arr[start], arr[i] = arr[i], arr[start]
    backtrack(0)
    return res

def itertools_way(arr):
    return list(permutations(arr))

max_total_time = 7

def constrained_routes(arr, max_time):
    res = []
    def backtrack(path, used, total_time):
        if path:
            res.append(tuple(path))
        for i in range(len(arr)):
            if not used[i]:
                t = attractions_info[arr[i]]["time"]
                if total_time + t <= max_time:
                    used[i] = True
                    path.append(arr[i])
                    backtrack(path, used, total_time + t)
                    path.pop()
                    used[i] = False
    used = [False] * len(arr)
    backtrack([], used, 0)
    return res

def route_popularity(route):
    return sum(attractions_info[place]["popularity"] for place in route)

def find_optimal_routes(routes):
    max_popularity = -1
    best_routes = []
    for r in routes:
        pop = route_popularity(r)
        if pop > max_popularity:
            max_popularity = pop
            best_routes = [r]
        elif pop == max_popularity:
            best_routes.append(r)
    return best_routes, max_popularity

routes_algo = algo(attractions)
routes_itertools = itertools_way(attractions)
print(f"Алгоритмический способ — количество маршрутов: {len(routes_algo)}")
print(f"Через itertools — количество маршрутов: {len(routes_itertools)}")
print("\nВсе возможные маршруты (алгоритмический способ):")
for r in routes_algo:
    print(r)
print("\nВсе возможные маршруты (itertools):")
for r in routes_itertools:
    print(r)

r_constrained = constrained_routes(attractions, max_total_time)
optimal, max_score = find_optimal_routes(r_constrained)
print(f"\nМаршруты с ограничением по времени ({max_total_time} ч): найдено {len(r_constrained)} маршрутов")
print("\nВсе маршруты с ограничением по времени:")
for r in r_constrained:
    print(r)
print(f"\nМаксимальная популярность маршрутов: {max_score}")
print("Оптимальные маршруты:")
for r in optimal:
    print(r)

def test_algo():
    algo(attractions)
def test_itertools():
    itertools_way(attractions)
def test_constrained():
    constrained_routes(attractions, max_total_time)

print("\nВремя выполнения (алгоритмический способ):", timeit.timeit(test_algo, number=1000))
print("Время выполнения (itertools):", timeit.timeit(test_itertools, number=1000))
print("Время выполнения (ограниченный перебор):", timeit.timeit(test_constrained, number=1000))
