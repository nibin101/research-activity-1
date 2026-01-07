import subprocess, psutil, time, csv
from math import comb

def catalan(n):
    return comb(2*n,n)//(n+1)

def benchmark(max_n, csvfile):
    rows=[]

    for n in range(2, max_n+1):
        print("Running n =", n)

        p = subprocess.Popen(
            ["python","6_distance_matrix.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        p.stdin.write((str(n)+"\n").encode())
        p.stdin.close()

        proc = psutil.Process(p.pid)
        peak = 0

        while True:
            if p.poll() is not None:
                break
            try:
                peak = max(peak, proc.memory_info().rss)
            except:
                pass
            time.sleep(0.02)

        trees = catalan(n)
        rows.append((n, trees, peak/1024/1024))
        print(f"Done n={n}  peak={peak/1024/1024:.2f} MB")

    with open(csvfile,"w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["n","number_of_trees","peak_memory_MB"])
        w.writerows(rows)

    print("\nSaved to",csvfile)


if __name__=="__main__":
    m=int(input("Enter max n (≤6): "))
    name=input("Enter CSV filename: ")
    benchmark(m,name)

