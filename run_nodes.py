import multiprocessing
import os

def run_node(script_name):
    os.system(f"python {script_name}")

if __name__ == "__main__":
    nodes = ["node1.py", "node2.py", "node3.py"]

    processes = []
    for node in nodes:
        p = multiprocessing.Process(target=run_node, args=(node,))
        p.start()
        processes.append(p)

    for p in processes:
        p.join()
