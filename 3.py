room = int(input('Nhập số lượng phòng học: '))

if room <= 0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc")
else:
    for room in range (1, room + 1):
        print(f'\nVui lòng nhập dữ liệu cho lớp {room}')
        rows = int(input('Nhập số hàng ghế: '))
        cols = int(input('Nhập số ghế mỗi hàng: '))
        
        if rows > 10 or cols > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        
        if rows <= 0 or cols <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        
        for i in range(rows):
            for j in range(cols):
                print("*", end="")
            print() 