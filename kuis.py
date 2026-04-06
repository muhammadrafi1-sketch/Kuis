import multiprocessing
import os
import time

def hitung_pangkat_nrp(data_input):
    """
    Fungsi ini merepresentasikan operasi yang sama 
    yang diterapkan pada subset data yang berbeda.
    """
    hasil = data_input ** 2
    print(f"[Proses PID: {os.getpid()}] Mengolah data: {data_input} | Hasil: {hasil}")
    time.sleep(1) 
    return hasil

if __name__ == "__main__":
    dataset = [126, 252, 378, 504, 630, 756, 882, 1008]
    
    print(f"--- EKSEKUSI DATA PARALLELISM (152024126) ---")
    print(f"Total data dalam antrean: {len(dataset)}\n")
    
    mulai = time.time()

    with multiprocessing.Pool(processes=4) as pool:
        hasil_akhir = pool.map(hitung_pangkat_nrp, dataset)

    selesai = time.time()

    print(f"\nSemua data selesai diproses dalam: {selesai - mulai:.2f} detik")
    print(f"Hasil Kolektif: {hasil_akhir}")