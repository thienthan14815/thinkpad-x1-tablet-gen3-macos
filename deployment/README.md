# Cài Tahoe 26.6.2 trên ThinkPad 20KK

Nhánh này dành cho i5-8250U, UHD 620 (8086:5917), Wi-Fi 8265 và SSD WD PC SN520 512 GB. Bảng GPT ban đầu có ESP 512 MiB và Mint ext4. Công cụ đối chiếu model, ổ, số sector, UUID và bố cục thực trước khi thu nhỏ. Mục tiêu là 120.000.000.000 byte (111,76 GiB).

## Chuẩn bị trên Mint

1. Chạy `python3 efi/build.py` từ gốc repo. Bản dùng để chẩn đoán màn hình đen được dựng bằng `python3 efi/build.py --vesa`.
2. Dùng `Utilities/macrecovery/macrecovery.py` từ OpenCorePkg 1.0.8 tải Recovery với board `Mac-CFF7D910A743CAAF`, MLB `00000000000000000` và `-os latest download`. Hai tệp phải khớp `recovery/SHA256SUMS` của build 25G83. [Tạo Recovery trên Linux](https://dortania.github.io/OpenCore-Install-Guide/installer-guide/linux-install.html)
3. Cắm nguồn. Trên đúng máy, chạy `sudo deployment/stage "$PWD/efi/private/EFI" /đường/dẫn/com.apple.recovery.boot`. Bước này sao lưu GPT, ESP và các mục UEFI vào `/var/backups/x1t-tahoe/before-*`, tạo initramfs bảo trì, chép Recovery vào gốc Mint và thêm hai mục vào GRUB. Bản sao cục bộ nằm ngay trên SSD của máy. Trước khi dùng bản sao để khôi phục GPT, đối chiếu kích thước hệ thống tệp ext4 và toàn bộ phân vùng đang sử dụng.
4. GRUB cho tám giây để chọn hệ điều hành. Chọn **Mint - reserve 120 GB for Tahoe (offline)** một lần. Công cụ kiểm tra ext4, thu nhỏ khi chưa mount, kiểm tra lại kích thước rồi mới ghi bảng GPT. Khi Mint chạy lại, xác nhận `lsblk -b -o NAME,SIZE,LABEL,MOUNTPOINTS` hiện p3 dung lượng 120000000000 và nhãn TAHOE120. Khi kích thước hay nhãn khác, kiểm tra nhật ký của lần khởi động đó trước khi cài.

## Vào Recovery và cài macOS

1. Trong GRUB chọn **OpenCore - macOS Tahoe**. Trong OpenCore chọn mục có hậu tố **(dmg)**. Giữ bàn phím USB và chuột USB kết nối. Tác giả dùng ThinkPad 20KK báo mất cảm ứng và trackpad trong Tahoe. [Ghi nhận trên 20KK](https://github.com/Baio1977/Lenovo-ThinkPad-X1-Tablet-Gen3)
2. Trong Disk Utility chọn View → Show All Devices. Chọn đúng **volume TAHOE120 khoảng 120 GB** trên WD SN520, bấm Erase, đặt tên **Tahoe**, chọn **APFS**. Ổ cha 512 GB chứa cả Mint và EFI.
3. Thoát Disk Utility, kết nối mạng và chọn **Reinstall macOS Tahoe**, đích **Tahoe**. Wi-Fi 8265 dùng AirportItlwm thử nghiệm. Với dock RTL8153, cắm cáp mạng có tín hiệu nếu Wi-Fi Recovery gặp lỗi. [Ghi nhận của người dùng 8265](https://github.com/laobamac/itlwm/issues/19)
4. Ở các lần khởi động trong khi cài, chọn **OpenCore - macOS Tahoe** trong GRUB, rồi **macOS Installer** trong OpenCore khi mục này còn xuất hiện. Khi bộ cài hoàn thành, chọn **Tahoe**. Trong Setup Assistant hoàn tất tài khoản cục bộ, chọn giao diện **Light**. Nếu đã tới desktop, mở **System Settings → Appearance → Light**.
5. Kiểm tra **About This Mac** hoặc `sw_vers`, giao diện Finder trên màn hình tích hợp, và **System Information → Graphics/Displays** để xác nhận GPU/Metal. Kiểm tra lại khả năng vào Mint bằng mục Linux Mint của GRUB.

## Chẩn đoán

Khi màn hình chuyển sang màu đen sau khi chọn Recovery, vào Mint, sao lưu riêng config hiện tại rồi thử config của bản EFI VESA. Tệp config có định danh SMBIOS của máy. Khi dùng VESA, mục tiêu kiểm tra là đường hiển thị. Bản EFI chính dùng WhateverGreen để kiểm tăng tốc đồ họa. OpenCore có thể ghi log ở gốc ESP. [Báo cáo về UHD 620 trên cùng dòng máy](https://www.reddit.com/r/hackintosh/comments/1wasfiq/thinkpad_x1_tablet_gen3_kaby_lake_i7_no/)

Bộ cài đầy đủ InstallAssistant.pkg cho build 25G83 có thể đặt cùng UnPlugged.command trên một volume phụ mà Recovery đọc được, khi cần cài qua nguồn ngoại tuyến. Ổ cài 120 GB và volume chứa bộ cài là hai volume riêng. [Hướng dẫn của tác giả UnPlugged](https://github.com/corpnewt/UnPlugged)

## Khởi động tự động trên máy đã chuẩn bị

Trên phiên Mint đang chạy, `sudo deployment/start-install` chọn mục bảo trì cho đúng một lần và hẹn khởi động lại sau một phút. Lưu công việc đang mở. Có thể hủy hẹn bằng `sudo shutdown -c` rồi xóa lựa chọn một lần bằng `sudo grub-editenv /boot/grub/grubenv unset next_entry`. Sau khi Mint xác nhận p3 đúng 120 GB và có nhãn TAHOE120, dịch vụ ghi mốc hoàn thành vào `/var/backups/x1t-tahoe/resize-complete`, rồi tự khởi động lại vào OpenCore. Khi còn cờ cài đặt, GRUB ưu tiên OpenCore và vẫn cho chọn Mint trong tám giây. Trong Mint, dùng `sudo rm -f /boot/grub/x1t-install-active` để đặt lại lựa chọn mặc định ban đầu. Kiểm tra dịch vụ bằng `journalctl -u x1t-after-resize` khi cần.

Tham số `--arm-only` chọn lượt bảo trì cho lần khởi động kế tiếp. Máy tiếp tục chạy Mint để hoàn tất sao lưu. Sau đó khởi động lại từ menu Mint.

## Lượt bảo trì từ USB Mint Live 22.3

Trên máy 20KK này, hai lần chọn initramfs bảo trì cũ đã trở về Mint khi p3 còn thiếu. Phép đo sau đó vẫn thấy p2 dài 999.163.904 sector, ext4 có 124.895.488 block. Nhật ký cũ chưa lưu câu lệnh lỗi đầu tiên. Lượt qua USB chạy công cụ của Mint Live và lưu đầu ra riêng cho từng lần thử.

1. Giữ USB Kingston DataTraveler đang cắm và nối nguồn. Mục GRUB một lần là **Mint Live USB - reserve 120 GB for Tahoe (offline)**. Bộ Live, kernel và EFI khởi động Mint sẵn có trên USB được giữ nguyên.
2. Tập lệnh chỉ thu nhỏ khi model, SSD, UUID, kích thước thật, bảng gốc và tình trạng không mount khớp nhau. Trên USB, `X1T-maintenance/run-*/live.log` lưu nhật ký phiên. `steps.log` lưu các kiểm tra và lệnh trước khi thoát. `verified.txt` xuất hiện sau khi xác nhận UUID EFI/Mint, kích thước ext4, vị trí p3, FAT32 và tên volume; tệp này cũng ghi Partition UUID của p3. Có thể đối chiếu `/var/backups/x1t-tahoe/resize-complete` từ Mint.
3. Khi kiểm tra xong, máy trở lại GRUB rồi vào OpenCore. Chọn mục Recovery **(dmg)**. Thử di chuột, click và gõ `sw_vers` trong Terminal. Trước khi Erase, dùng `diskutil list` và `diskutil info /dev/diskXsY` với tên thiết bị quan sát được. Đối chiếu volume con TAHOE120, 120.000.000.000 byte và Partition UUID trên USB. Đặt tên đích **Tahoe**, dùng APFS. [Bản đồ cổng USB trên 20KK](../efi/USB-RECOVERY.md)
4. Nếu bước thu nhỏ lỗi, máy trở về Mint. Đọc thư mục `run-*` mới nhất trên USB, đo lại cả block count và bảng GPT trước khi chọn hành động tiếp theo. Phím **F12 → Ubuntu → Linux Mint 22.3 Cinnamon** cũng đưa về Mint. Chọn mục **Start Linux Mint** của USB để vào môi trường cứu hộ thông thường.

Đã chạy thử toàn bộ quy trình với bộ Mint Live trên Kingston trong QEMU/OVMF. Kernel, initrd và squashfs đã đối chiếu với manifest của USB. Trên ổ NVMe ảo có cùng kích thước và bố cục, `live-resize` chạy bằng systemd, ghi nhật ký ra USB ảo, giữ nguyên nội dung tệp kiểm tra của Mint, xác minh TAHOE120 đúng 120.000.000.000 byte và trả trạng thái 0. Thử sai UUID đã dừng trước khi đổi kích thước. Để xác nhận lượt chạy trên SSD thật, đọc `verified.txt` từ thư mục kết quả mới trên Kingston.

### Chạy từ desktop Mint Live trên Kingston

Sau lần khởi động tự động, SSD thật còn p1 và p2 và trên USB chưa xuất hiện thư mục log mới. Để quan sát trực tiếp, giữ USB và nguồn AC, khởi động lại, bấm F12 ở logo Lenovo, chọn USB HDD Kingston và **Start Linux Mint 22.3 Cinnamon 64-bit**. Tại desktop Live, giữ các volume trên SSD chưa mount, mở Terminal bằng Ctrl+Alt+T và chạy `sudo bash /cdrom/Tahoe`. Lệnh này giữ nguyên kiểm tra USB, nguồn, UUID, trạng thái ext4 và GPT trước khi ghi. Khi hiện `Verified 120000000000 bytes` và `Tahoe maintenance exit 0`, khởi động lại để vào OpenCore. Khi có lỗi, giữ nguyên màn hình và thu thông báo cùng nhật ký trên USB.

Nếu F12 không cho chọn Kingston, trên Mint đã cài dùng `sudo deployment/boot-live-from-ssd "/media/bently/LINUX MINT"`. Lệnh này chép kernel và initrd Live đã kiểm vào `/boot/x1t-kingston` và đặt GRUB một lần. Khi khởi động lại bình thường, để GRUB đếm ngược. Linux sẽ nhận Kingston và mở desktop Live; tại đó chạy `sudo bash /cdrom/Tahoe`. Nếu hiện thông báo Casper không tìm được thiết bị, chụp nguyên màn hình. Giữ Kingston và nguồn AC cắm. Mục Linux Mint thông thường vẫn có trong GRUB ở lần khởi động kế tiếp.
