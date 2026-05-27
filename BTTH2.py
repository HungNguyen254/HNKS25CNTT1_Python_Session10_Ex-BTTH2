Musics = []
while True:
    print('=======MENU Quản lý danh sách phát=======')
    print('1.Thêm bài hát vào danh sách phát')
    print('2.Xem danh sách phát')
    print('3.Xóa bài hát khỏi danh sách')
    print('4.Sắp xếp và trích xuất danh sách')
    print('5.Thoát chương trình')
    Choose = input('Nhập lựa chọn của bạn: ')
    match Choose:
        case '1':
            while True:
                print('-- Thêm bài hát --')
                print('1.Thêm vào cuối danh sách')
                print('2.Thêm vào vị trí bất kỳ')
                Choice_add_song = input('Nhập lựa chọn của bạn: ')
                match Choice_add_song:
                    case '1':
                        New_song_name = input('Nhập tên bài hát mới: ')
                        Musics.append(New_song_name)
                        print(f'Đã thêm bài hát {New_song_name} vào danh sách phát')
                        break
                    case '2':
                        New_song_name = input('Nhập tên bài hát mới: ')
                        Index_song = int(input('Nhập vị trí bạn muốn thêm vào: '))
                        Musics.insert(Index_song,New_song_name)
                        print(f'Đã thêm bài hát {New_song_name} vào danh sách phát')
                        break
        case '2':
            print('Danh sách phát')
            for index,name in enumerate(Musics):
                print(index + 1,'.',name)
            if Musics == []:
                print('Hiện tại chưa có danh sách phát')
        case '3':
            while True:
                print('-- Xóa bài hát --')
                print('1.Xóa theo tên bài hát')
                print('2.Xóa theo số thứ tự')
                Choose_delete = input('Nhập lựa chọn của bạn')
                match Choose_delete:
                    case '1':
                        Delete_name_song = input('Nhập tên bài hát muốn xóa: ')
                        for i in Musics:
                            if i == Delete_name_song:
                                Musics.remove(Delete_name_song)
                                print(f'Đã xóa bài hát {Delete_name_song}')
                            else:
                                print('Bài hát không có trong danh sách phát')
                        break
                    case '2':
                        Delete_song_number = int(input('Nhập số thứ tự của bài hát muốn xóa: '))
                        for index,name in enumerate(Musics):
                            if index + 1 == Delete_song_number:
                                Musics.pop(index)
                                print(f'Đã xóa thành công bài hát có vị trí thứ {index+1}')
                        break
        case '4':
            while True:
                print('-- Sắp xếp và trích xuất danh sách --')
                print('1.Sắp xếp danh sách theo bảng chữ cái A-Z')
                print('2.Hiển thị 3 bài hát đầu tiên')
                Choose_sort = input('Nhập lựa chọn của bạn: ')
                match Choose_sort:
                    case '1':
                        print('Danh sách sau khi sắp xếp')
                        print(Musics.sort())
                        break
                    case '2':
                        print('3 bài hát đầu tiên')
                        print(Musics[:3])
                        break
        case '5':
            break
        case _:
            print('Cú pháp không hợp lệ')
                        