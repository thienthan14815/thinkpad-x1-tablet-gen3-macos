# EFI thử Tahoe trên ThinkPad X1 Tablet Gen 3 (20KK)

Chạy `python3 build.py` bằng tài khoản thường trên Linux x86-64. Script kiểm SHA-256 của từng tệp trong `sources.json`, dựng EFI vào `private/EFI/` rồi kiểm cấu hình bằng `ocvalidate` 1.0.8. Mỗi lần dựng giữ lại cây EFI cũ trong `private/builds/`. Thư mục tải xuống, serial, MLB, ROM và UUID nằm trong `private/` với quyền truy cập riêng. Giữ bản sao riêng của `private/identity.plist` khi chuyển sang máy chuẩn bị khác.

Repo mẫu ghi nhận Recovery Tahoe 26.6.2. Cấu hình phần cứng lấy từ commit e6ef224 của dự án 20KK mà repo dẫn tới. Máy đích nhận diện là ThinkPad X1 Tablet Gen 3, BIOS 1.49, i5-8250U, UHD 620 PCI 8086:5917, Intel 8265 PCI 8086:24fd và SSD WD PC SN520. Máy tác giả EFI dùng BIOS 1.51. [Repo mẫu](https://github.com/thienthan14815/thinkpad-x1-tablet-gen3-macos) · [EFI 20KK](https://github.com/Baio1977/Lenovo-ThinkPad-X1-Tablet-Gen3/tree/e6ef224fdbe0e5ceacde404f021f28cdcc49c36c)

EFI dùng picker văn bản tích hợp và chờ chọn mục Recovery. OpenHfsPlus và Ext4Dxe đọc volume chứa Recovery. Ảnh Recovery cần chữ ký Apple. SMBIOS MacBookPro16,2 tương ứng mẫu MacBook Pro 13-inch 2020 bốn cổng. Cấu hình dùng SIP mặc định, SSDT của 20KK và các thuộc tính framebuffer từ tệp plist của tác giả. Bộ kext tải Lilu, VirtualSMC, WhateverGreen, ECEnabler, SMCBatteryManager và bản thử nghiệm AirportItlwm cho Darwin 25. [Danh sách máy Tahoe của Apple](https://support.apple.com/en-us/122867) · [Phát hành Wi-Fi cho Tahoe](https://github.com/laobamac/itlwm/releases/tag/v2.4.0-alpha)

Đã kiểm cả hai cấu hình bằng ocvalidate, kiến trúc x64 của các tệp EFI, checksum AML, đường dẫn kext và PCI ID của driver Wi-Fi. Cần kiểm trên máy thật các mục Recovery, chọn mạng, hiển thị màn hình trong, nhận chuột/bàn phím, tăng tốc Metal và desktop Light. Thiết bị USB quan sát được trên Mint gồm chuột Razer, đầu thu Keychron và dock RTL8153. Cắm cả chuột và bàn phím trước khi vào Recovery. Wi-Fi bản alpha cần xác nhận khả năng kết nối ngay trong Recovery. Ethernet cần cáp có tín hiệu. Tác giả 20KK báo mất touchpad và cảm ứng trên Tahoe. Cấu hình đầu tiên tập trung vào màn hình và thiết bị USB. Âm thanh, cảm ứng, Bluetooth và sleep cần kiểm thử riêng.

Nếu picker xuất hiện nhưng màn hình trong đen lúc chuyển sang đồ họa, chạy `python3 build.py --vesa`. Bản chẩn đoán ở `private/EFI-vesa/` dùng cùng bộ định danh và thêm `-igfxvesa`. Khi thử xong, trở lại cấu hình chính để kiểm Metal. OpenCore ghi log vào volume EFI nếu firmware cho phép. Khi boot lại Mint, dùng boot entry Mint/ubuntu của firmware. [Tài liệu WhateverGreen](https://github.com/acidanthera/WhateverGreen)

### Thử môi trường UEFI

Trên QEMU 8.2.2 với OVMF, một bản sao EFI đã khởi động và hiện mục `Tahoe-Test (dmg)`. Ảnh NVMe dùng GPT, phân vùng FAT32 riêng chứa EFI và phân vùng ext4 riêng chứa `/com.apple.recovery.boot/BaseSystem.{dmg,chunklist}`. Phân vùng ext4 tạo bằng thiết lập mke2fs mặc định của máy Mint này, có 64bit, extent, flex_bg và metadata_csum. Bài thử đọc/ghi trên snapshot của ảnh đĩa ảo. Trên máy thật, chọn mục có đuôi `(dmg)`, tên volume có thể khác. Bước tiếp theo để xác nhận trên phần cứng là khởi động đến cửa sổ Recovery. [Ảnh picker từ máy ảo](picker-ext4-qemu.png)

Lần thử thứ hai bật thêm `metadata_csum_seed` và `orphan_file`, chạy e2fsck trên ảnh ext4 rồi khởi động lại snapshot. Picker vẫn thấy Recovery.
