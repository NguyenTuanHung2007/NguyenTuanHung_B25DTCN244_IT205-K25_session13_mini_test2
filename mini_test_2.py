car_park = []
next_id = 1

while True:
    print('''==== QUẢN LÝ BÃI XE - SMART PARKING ====
1. Thêm xe mới vào bãi
2. Hiển thi danh sách xe trong bãi
3. Tìm kiếm theo mã (id)
4. Xoá xe khỏi bãi (khi xe ra)
5. Thoát chương trình
          ''')
    choice = input('Nhập lựa chọn: ').strip()

    if choice == '1':
        while True:
            type = input('Nhập loại xe: ').strip()
            if type:
                break
            print('Loại xe không được để trống. Vui lòng nhập lại!')
        while True:
            owner = input('Nhập chủ xe: ').strip()
            if owner:
                break
            print('Chủ xe không được để trống. Vui lòng nhập lại!')

        car = {
            'id': next_id,
            'type': type,
            'owner': owner
        }
        car_park.append(car)
        print(f'Đã thêm xe thành công')
        next_id += 1

    elif choice == '2':
        if not car_park:
            print('Bãi xe hiện đang trống!')
        else:
            print('Danh sách xe trong bãi:')
            for car in car_park:
                print(f'- ID: {car['id']} | Loại xe: {car['type']} | Chủ xe: {car['owner']}')

    elif choice == '3':
        if not car_park:
            print('Bãi xe chưa có xe nào')
        else:
            id_str = input('Nhập id cần tìm: ').strip()
            if not id_str.isdigit():
                print('ID không hợp lệ, vui lòng nhập lại')
            else:
                search_id = int(id_str)
                found = None
                for car in car_park:
                    if car['id'] == search_id:
                        found = car
                        break
                if found is None:
                    print(f'Không tìm thấy xe có ID {search_id}')
                else:
                    print(f'Tìm thấy: ID: {found['id']} | Loại xe: {found['type']} | Chủ xe: {found['owner']}')

    elif choice == '4':
        if not car_park:
            print('Bãi xe chưa có xe nào')
        else:
            id_str = input('Nhập id xe cần xoá: ').strip()
            if not id_str.isdigit():
                print('ID không hợp lệ, vui lòng nhập lại!')
            else:
                remove_id = int(id_str)
                existed = False
                for i in range(len(car_park)):
                    if car_park[i]['id'] == remove_id:
                        existed = True
                        removed = car_park.pop(i)
                        print(f'Đã xoá xe ra khỏi bãi: ID {removed['id']}')
                        break
                if not existed:
                    print('Không tìm thấy xe để xóa!')

    elif choice == '5':
        print('Thoát chương trình')
        break

    else:
        print('Lựa chọn không hợp lệ, vui lòng nhập lại')
