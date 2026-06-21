import time


def selection_sort(arr: list[int]) -> list[int]:
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

def read_numbers(filename: str) -> list[int]:
    with open(filename, "r") as f:
        return [int(line.strip()) for line in f]
    
if __name__ == "__main__":
    for filename in ["small.txt", "medium.txt", "large.txt"]:
        numbers = read_numbers(filename)
        start = time.perf_counter()
        selection_sort(numbers)
        elapsed = time.perf_counter() - start
        print(f"{filename}: {len(numbers)} numbers, sorted in {elapsed:.4f} seconds")