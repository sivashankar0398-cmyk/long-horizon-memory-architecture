import matplotlib.pyplot as plt


def plot_memory_growth(baseline_tokens, acc_tokens, save_path=None):
    plt.figure(figsize=(8,5))
    plt.plot(baseline_tokens, label="Transcript Replay")
    plt.plot(acc_tokens, label="Structured Memory")
    plt.xlabel("Turn")
    plt.ylabel("Prompt Tokens")
    plt.title("Memory Growth Over Turns")
    plt.legend()
    plt.grid(True)

    if save_path:
        plt.savefig(save_path, dpi=300)

    plt.show()


def plot_retention(baseline_retention, acc_retention, save_path=None):
    plt.figure(figsize=(8,5))
    plt.plot(baseline_retention, label="Transcript Replay")
    plt.plot(acc_retention, label="Structured Memory")
    plt.xlabel("Turn")
    plt.ylabel("Constraint Retention")
    plt.ylim(0,1)
    plt.legend()
    plt.grid(True)

    if save_path:
        plt.savefig(save_path, dpi=300)

    plt.show()
