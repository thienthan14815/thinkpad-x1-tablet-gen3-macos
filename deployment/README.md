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
