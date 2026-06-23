import matplotlib.pyplot as plt

def plot_speedup(all_results, max_p):
    plt.figure(figsize=(10, 6))

    max_sp = max(r[2] for results in all_results.values() for r in results)
    y_top = max(max_p, max_sp) + 1

    for filename, results in all_results.items():
        p_values = [r[0] for r in results]
        sp_values = [r[2] for r in results]
        plt.plot(p_values, sp_values, marker='o', label=filename)

    ideal_p = list(range(1, max_p + 1))
    plt.plot(ideal_p, ideal_p, linestyle='--', color='gray', label='Linear Acceleration (Ideal)')

    plt.xlabel("Number of processes (P)")
    plt.ylabel("Acceleration Sp = T1/Tp")
    plt.title("Dependence of acceleration on the number of processes")
    plt.xticks(range(1, max_p + 1))
    plt.ylim(0, y_top)
    plt.legend()
    plt.grid(True)
    plt.savefig("speedup.png")
    plt.show()


def plot_time(all_results: dict[str, list[tuple[int, float, float]]], max_p: int) -> None:
    plt.figure(figsize=(10, 6))

    for filename, results in all_results.items():
        p_values = [r[0] for r in results]
        tp_values = [r[1] for r in results]
        plt.plot(p_values, tp_values, marker='o', label=filename)

    plt.xlabel("Number of processes (P)")
    plt.ylabel("Lead time (sec)")
    plt.title("Dependence of time on the number of processes")
    plt.xticks(range(1, max_p + 1))
    plt.legend()
    plt.grid(True)
    plt.savefig("time.png")
    plt.show()