from functools import reduce
from multiprocessing import Process, Queue
import multiprocessing
from sorter import read_numbers, selection_sort
import time
from report import plot_speedup, plot_time

def split_list(arr: list[int], p: int) -> list[list[int]]:
    chunk_size = len(arr) // p
    result = []
    for i in range(p):
        start = i*chunk_size
        end = None if i == p - 1 else (i + 1) * chunk_size
        result.append(arr[start:end])
    return result

def worker(chunk: list[int], index: int, queue: Queue) -> None:
    sorted_chunk = selection_sort(chunk)
    queue.put((index, sorted_chunk))

def merge(a: list[int], b: list[int]) -> list[int]:
    merged = []
    i, j = 0, 0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])
    merged.extend(b[j:])
    return merged

def parallel_sort(arr: list[int], p: int) -> list[int]:
    chunks = split_list(arr, p)
    queue = Queue()
    processes = []
    
    for index, chunk in enumerate(chunks):
        process = Process(target=worker, args=(chunk, index, queue))
        processes.append(process)
        process.start()
    
    results = []
    for _ in range(len(processes)):
        results.append(queue.get())

    for process in processes:
        process.join()

    results.sort(key=lambda x: x[0])
    sorted_chunks = [result[1] for result in results]

    return reduce(merge, sorted_chunks)


if __name__ == "__main__":
    max_p = 8
    files = ["small.txt", "medium.txt", "large.txt"]

    all_results = {}

    for filename in files:
        numbers = read_numbers(filename)

        start = time.perf_counter()
        selection_sort(numbers.copy())
        t1 = time.perf_counter() - start

        results = []
        for p in range(1, max_p + 1):
            start = time.perf_counter()
            parallel_sort(numbers,p)
            tp = time.perf_counter() - start
            sp = t1 / tp
            results.append((p, tp, sp))
            print(f"{filename}: p={p}, Tp={tp:.4f}s, Sp={sp:.2f}")

        all_results[filename] = results
    plot_speedup(all_results, max_p)
    plot_time(all_results, max_p)