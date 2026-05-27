def shell_sort(arr):
    n = len(arr)
    gap = n // 2
    
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            
            while j >= gap and arr[j - gap].lower() > temp.lower():
                arr[j] = arr[j - gap]
                j -= gap
                
            arr[j] = temp
            
        gap //= 2

if __name__ == "__main__":
    input_user = input("Masukkan nama-nama peserta (pisahkan dengan tanda koma):\n> ")
    my_data = [nama.strip() for nama in input_user.split(",") if nama.strip() != ""]
    
    if len(my_data) == 0:
        print("Daftar nama kosong!")
    else:
        print(f"List asli: {my_data}")
        
        shell_sort(my_data)
        
        print(f"List setelah diurutkan: {my_data}")
        
