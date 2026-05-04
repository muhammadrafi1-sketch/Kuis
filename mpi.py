from mpi4py import MPI
import time

def main():
    # Inisialisasi komunikator
    comm = MPI.COMM_WORLD
    # Mendapatkan rank (ID proses) dan size (total proses)
    rank = comm.Get_rank()
    size = comm.Get_size()

    if rank == 0:
        # Analogi: Single Thread Start (Master Process)
        print(f"Master (Rank {rank}): Program dimulai dengan total {size} proses.\n")

    # Barrier digunakan untuk sinkronisasi awal (opsional)
    comm.Barrier()

    # Analogi: Fork & Parallel Execution
    # Setiap proses (termasuk Rank 0) menjalankan bagian ini secara paralel
    print(f"Process {rank}: Memulai pekerjaan...")
    
    # Simulasi pekerjaan berat
    time.sleep(2) 
    
    print(f"Process {rank}: Selesai bekerja.")

    # Analogi: Join (Sinkronisasi agar semua selesai sebelum lanjut)
    comm.Barrier()

    if rank == 0:
        # Analogi: Back to Single Thread
        print("\nSemua proses telah sinkron (Joined). Kembali ke kontrol utama.")

if __name__ == "__main__":
    main()