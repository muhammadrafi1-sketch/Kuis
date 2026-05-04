import time

def static_load_balancing():
    # Representasi 4 Node/Server dengan beban kerja (tasks) awal yang tidak merata
    # Skenario NRP Genap: Distribusi Awal Tidak Merata
    nodes = {
        "Server_A": 90,
        "Server_B": 15,
        "Server_C": 55,
        "Server_D": 20
    }
    
    total_load = sum(nodes.values())
    ideal_load = total_load / len(nodes)
    
    print(f"--- Inisialisasi Sistem (NRP Genap: {152024126}) ---")
    print(f"Beban Awal: {nodes}")
    print(f"Target Beban Ideal per Node: {ideal_load}\n")
    print("Mengeksekusi penyeimbangan beban...")
    
    iterations = 0
    start_time = time.time()

    # Proses migrasi beban hingga mencapai distribusi ideal
    while any(val != ideal_load for val in nodes.values()):
        iterations += 1
        
        # Cari node dengan beban tertinggi dan terendah
        overloaded_node = max(nodes, key=nodes.get)
        underloaded_node = min(nodes, key=nodes.get)
        
        # Migrasikan 5 unit beban per langkah (simulasi proses bertahap)
        transfer_unit = 5
        nodes[overloaded_node] -= transfer_unit
        nodes[underloaded_node] += transfer_unit
        
        # Print log setiap 3 iterasi agar tidak terlalu panjang
        if iterations % 3 == 0:
            print(f"Iterasi {iterations}: Memindahkan beban dari {overloaded_node} ke {underloaded_node}")

    end_time = time.time()
    
    print("\n--- Hasil Akhir ---")
    print(f"Distribusi Ideal Tercapai: {nodes}")
    print(f"Total Iterasi: {iterations}")
    print(f"Waktu Eksekusi Sistem: {(end_time - start_time) * 1000:.4f} ms")

if __name__ == "__main__":
    static_load_balancing()