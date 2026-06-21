import random
import time


def generate_file(filename: str, n: int, low: int = 0, high: int = 1_000_000) -> None:
    numbers = [random.randint(low, high) for _ in range(n)]
    text = "\n".join(map(str, numbers))
    with open(filename, "w") as f:
        f.write(text)
        
def main():
    sizes = {
        "small.txt": 10000,
        "medium.txt": 20000,
        "large.txt": 30000,
    }
    
    for filename, n in sizes.items():
        start = time.perf_counter()
        generate_file(filename, n)
        elapsed = time.perf_counter() - start
        print(f"{filename}: {n} numbers, generated in {elapsed:.4f} s ({elapsed * 1000:.2f} ms)")


if __name__ == "__main__":
    main()