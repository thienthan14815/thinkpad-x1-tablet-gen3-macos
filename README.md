# macOS cho Lenovo ThinkPad X1 Tablet Gen 3

Hồ sơ mẫu ban đầu ghi nhận máy đích của VXNQR dùng **Intel Core i5-8250U, RAM 8 GB, Intel UHD Graphics 620**. Cần đọc mã máy Lenovo (20KJ hoặc 20KK), phiên bản BIOS và model SSD trên thiết bị. Tại thời điểm lập hồ sơ mẫu, EFI cho chiếc máy này chưa được dựng hoặc thử boot. [Hồ sơ cài macOS và kết quả kiểm kê](docs/ho-so-cai-macos.md)

## Triển khai trên ThinkPad 20KK

Nhánh `tahoe-20kk-deployment` đã đối chiếu máy vật lý chạy Mint 22.3: i5-8250U, BIOS 1.49, UHD 620, Intel 8265 và WD PC SN520 512 GB. OpenCore 1.0.8 và Recovery Tahoe 26.6.2 (25G83) đã được chép lên máy. Hai cấu hình EFI qua ocvalidate, và picker nhận Recovery từ ext4 trong hai lần thử UEFI ảo. Bài thử thu nhỏ ext4 trên ảnh đĩa cùng kích thước đã giữ đúng nội dung tệp kiểm tra.

Đã kiểm tra bản sao GPT và ESP trước khi chia ổ. GRUB đã đặt lượt bảo trì để dành 120.000.000.000 byte cho Tahoe. Mốc xác nhận thành công trên ổ thật nằm tại `/var/backups/x1t-tahoe/resize-complete` sau lượt bảo trì. Việc vào desktop Tahoe, giao diện Light và Metal cần kiểm tra trực tiếp trên ThinkPad. [Hướng dẫn cài và quay về Mint](deployment/README.md) · [Cấu hình EFI và phép thử](efi/README.md)

### Cập nhật sau lần thử trên máy thật

Journal Mint ghi hai lượt đã vào đúng mục bảo trì ban đầu. Cả hai kết thúc khi p3 còn thiếu. Đo lại trực tiếp trên máy thấy ext4 có 124.895.488 block và p2 vẫn còn 511.571.918.848 byte. Theo ghi nhận bàn giao, màn hình tích hợp đã hiện chỉ dẫn ghép chuột/bàn phím của Apple khi thử Recovery.

Đã xác minh bản sao các thư mục người dùng đã chọn, GPT, ESP và lịch sử Git trên USB Kingston đang chứa Mint Live. Cấu hình EFI trên SSD đã bật bản đồ cổng cho chuột và bàn phím qua HS06 và qua kiểm tra ocvalidate. Lượt bảo trì kế tiếp chạy từ USB, lưu lệnh lỗi hoặc kết quả đối chiếu p3 ngay trên USB. Xem mục *Lượt bảo trì từ USB Mint Live 22.3* trong hướng dẫn. [Bảo trì và cài Tahoe](deployment/README.md) · [Chẩn đoán USB](efi/USB-RECOVERY.md)

## Các bản macOS

- **Tahoe 26.6.2, build 25G83** có sẵn trên máy chuẩn bị. Cặp Internet Recovery gồm `BaseSystem.dmg` và `BaseSystem.chunklist`. Cả chữ ký Apple và 92 khối của ảnh đã được kiểm tra. Khi cài từ Recovery, ThinkPad cần có kết nối tới máy chủ Apple. [Biên nhận nguồn và dung lượng](recovery/apple-receipt.json) · [SHA-256](recovery/SHA256SUMS)
- **Sequoia 15** là phương án thử trước nếu ưu tiên dùng trackpad và cảm ứng. Người thử trên máy 20KK cùng cấu hình báo mất cả hai khi boot Tahoe. Recovery Sequoia cần tải riêng. [Kết quả trên mẫu 20KK](https://github.com/Baio1977/Lenovo-ThinkPad-X1-Tablet-Gen3/blob/e6ef224fdbe0e5ceacde404f021f28cdcc49c36c/README.md)

## Lấy lại và kiểm tra Recovery Tahoe

Trên máy chuẩn bị, hai tệp đã nằm trong `recovery/com.apple.recovery.boot/`. Khi clone sang máy khác, chép hai tệp từ bản sao ngoại tuyến vào cùng đường dẫn. Biên nhận cũng lưu tên máy chủ Apple, đường dẫn gốc, kích thước và hash cho từng tệp. Git theo dõi biên nhận và bảng hash. Chạy lệnh sau từ gốc repo trên Linux để kiểm lại bản sao.

```bash
(cd recovery/com.apple.recovery.boot && sha256sum --strict --check ../SHA256SUMS)
```

Nếu cần tải mới từ Apple, dùng `macrecovery.py` theo hướng dẫn tạo bộ cài. Apple có thể trả build mới hơn cho truy vấn `latest`. Để khôi phục đúng 25G83, dùng cặp tệp khớp cả hai hash trên. [Tạo Recovery từ Linux](https://dortania.github.io/OpenCore-Install-Guide/installer-guide/linux-install.html)

## Kiểm tra đầu tiên trên ThinkPad

Trong PowerShell trên chính Lenovo, hai lệnh này cho biết model và ổ vật lý cần đối chiếu trước khi chọn cấu hình.

```powershell
Get-CimInstance Win32_ComputerSystemProduct | Select-Object Name, Version
Get-PhysicalDisk | Select-Object FriendlyName, FirmwareVersion, BusType, Size
```

Các bước thu PCI ID, USB, ACPI và thử bộ nhập liệu nằm trong hồ sơ. Những đường dẫn bắt đầu bằng `~/razer-blade-tahoe` hoặc `~/Backups` ở đó trỏ về bằng chứng của dự án cũ trên máy chuẩn bị. [Hồ sơ ThinkPad](docs/ho-so-cai-macos.md)
