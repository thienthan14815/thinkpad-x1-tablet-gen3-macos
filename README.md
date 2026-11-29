# macOS cho Lenovo ThinkPad X1 Tablet Gen 3

Máy đích của VXNQR dùng **Intel Core i5-8250U, RAM 8 GB, Intel UHD Graphics 620**. Cần đọc mã máy Lenovo (20KJ hoặc 20KK), phiên bản BIOS và model SSD trên thiết bị. EFI cho chiếc máy này chưa được dựng hoặc thử boot. [Hồ sơ cài macOS và kết quả kiểm kê](docs/ho-so-cai-macos.md)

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
