# Chuột và bàn phím trong Recovery Tahoe trên 20KK

Mint theo dõi được chuột Razer và đầu thu Keychron trên nhánh `1-6.3`, qua hai tầng hub USB 2 đến cổng HS06 của Intel 8086:9d2f tại 00:14.0. Firmware đánh dấu HS06 là `not used` dù Mint đọc được cả hai HID. Phần USB 3 của dock và Ethernet RTL8153 đi qua một controller khác, Intel Alpine Ridge 8086:15d4 ở cổng SS02. Bản EFI đầu tiên thiếu bản đồ cổng.

Bản đồ dùng bảy cổng trên controller tích hợp và hai cổng trên Alpine Ridge. IORegistry do tác giả 20KK công bố cho biết bàn phím ThinkPad tháo rời ở HS01, hub ở HS06, webcam ở HS08, Bluetooth ở HS09 và hub USB 3 ở SS02. Cổng HS07 có cùng kiểu đầu nối với HS06. Kiểu đầu nối của toàn bộ chín cổng lấy từ IORegistry này. Địa chỉ cổng đối chiếu với sysfs và đường dẫn ACPI trên máy đích. [IORegistry của 20KK](https://github.com/Baio1977/Lenovo-ThinkPad-X1-Tablet-Gen3/blob/e6ef224fdbe0e5ceacde404f021f28cdcc49c36c/X1%20Tablet%203%C2%B0Gen.ioreg)

| Controller | Cổng map | Kiểu đầu nối |
|---|---|---|
| 8086:9d2f | HS01 | 0 |
| 8086:9d2f | HS02, HS05, HS08, HS09 | 255 |
| 8086:9d2f | HS06, HS07 | 10 |
| 8086:15d4 | SS01 (địa chỉ 3), SS02 (địa chỉ 4) | 10 |

`ThinkPadUSBMap.kext` dùng class AppleUSBHostMergeProperties có trong Recovery 25G83 và chọn hai controller theo PCI ID của parent, SMBIOS MacBookPro16,2. Bản đồ ghi các cặp khóa `usb-port-number` / `usb-port-type` và `port` / `UsbConnector`. Darwin 25.0.0–25.99.99 được kích hoạt trong OpenCore. XhciPortLimit giữ giá trị false. Cả cấu hình thường và cấu hình VESA đều qua ocvalidate 1.0.8. [Cấu trúc bản đồ Tahoe của USBMap](https://github.com/corpnewt/USBMap/blob/e07b6c0f19e8112887741bd486545d3c8411040e/USBMap.py#L795) · [Cách USBToolBox chọn PCI ID của parent](https://github.com/USBToolBox/tool/blob/master/base.py)

Khi boot thử, giữ nguyên dây và hub để kiểm tra chính đường HS06 đã đo. Trong Recovery, mở Terminal, thử gõ `sw_vers`, di chuyển chuột và bấm chọn. Nếu vẫn tới màn hình `support.apple.com/macsetup`, thử gắn bàn phím rời ThinkPad vào chân kết nối HS01, hoặc cắm một bàn phím USB có dây qua đầu chuyển USB-C đơn trực tiếp vào máy, rồi đổi cổng USB-C. Ghi lại thiết bị và cổng nào hoạt động trong từng pha. Bản đồ hiện đã kiểm tĩnh, khả năng nhập liệu cần được xác nhận trên Recovery thật. [Người dùng báo lỗi tương tự trên Tahoe](https://www.reddit.com/r/hackintosh/comments/1x21jp5/usb_problems/)

Giữ một bản config.plist cũ ở kho sao lưu riêng. Chép bộ kext vào EFI/OC/Kexts trước, kiểm tra config bằng ocvalidate rồi mới thay config.plist. Để hoàn tác, vào Mint qua F12 → Ubuntu và khôi phục config cũ. OpenCore chỉ nạp các kext có trong cấu hình đang dùng.
