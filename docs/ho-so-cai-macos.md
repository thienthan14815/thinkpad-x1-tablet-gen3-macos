# Hồ sơ cài macOS cho Lenovo ThinkPad X1 Tablet Gen 3

**Ngày kiểm kê 29/11/2026 · Máy đích do VXNQR mô tả có Core i5-8250U, RAM 8 GB và Intel UHD Graphics 620.**

Trên máy hiện tại đã có **Apple Recovery macOS Tahoe 26.6.2, build 25G83**. Tôi đã kiểm lại SHA-256, chữ ký Apple và đủ 92 khối của ảnh. Có thể lấy cặp tệp Recovery này để thử Tahoe trên Lenovo. Toàn bộ EFI tự dựng tìm thấy trong dự án lại dành cho **Razer Blade RZ09-0116, Haswell, HD 4600**. Chưa tìm thấy EFI hay bản kiểm kê phần cứng lấy từ chính chiếc ThinkPad của bạn.

**Bước đầu trên Lenovo là đọc mã máy và model SSD.** Lenovo có một SKU X1 **Tablet** Gen 3 khớp cả CPU, RAM lẫn GPU bạn nêu. Dòng Tablet này dùng mã máy **20KJ hoặc 20KK**. Vì tên bạn ghi có cả “Carbon” và “Tablet”, tài liệu dùng Tablet Gen 3 làm giả định. Nếu firmware hiện tên X1 Carbon hoặc mã máy khác, cần chọn lại tài liệu và EFI theo mã đó. [Dòng máy trong Lenovo PSREF](https://psref.lenovo.com/Product/ThinkPad_X1_Tablet_3rd_Gen?ViewSpec=true) · [SKU 20KJ0003UE có đúng cấu hình](https://psref.lenovo.com/Detail/ThinkPad_X1_Tablet_3rd_Gen?M=20KJ0003UE)

## Chọn phiên bản cho chiếc tablet

| Mục tiêu | Bằng chứng và hướng dùng |
|---|---|
| Muốn dùng bàn phím rời, trackpad và cảm ứng hằng ngày | **Tôi đề xuất thử Sequoia 15 trước** nếu máy đúng 20KJ/20KK. Chủ máy 20KK có cùng i5-8250U, RAM 8 GB và UHD 620 đã công bố cấu hình Sequoia, bảng ACPI, bản ghi IORegistry và kết quả thử phần cứng. Cần lấy Recovery Sequoia riêng. Trong dữ liệu dự án đọc được chỉ xác định được cặp Recovery Tahoe. |
| Muốn tiếp tục đúng dự án **Tahoe 26** | Cặp 25G83 đã có sẵn. Người duy trì mẫu 20KK báo Tahoe boot được nhưng mất **trackpad USB và cảm ứng I²C**, âm thanh cũng cần vá thêm. Có thể chuẩn bị chuột, bàn phím USB và thử Recovery qua hub USB-C trước khi chọn đĩa cài. Chưa có kết quả cho bản 25G83 trên chiếc Lenovo của bạn. |

Hồ sơ 20KK ghi nhận bàn phím và trackpad qua USB, cảm ứng và bút, tăng tốc GPU, báo pin, sleep/wake và âm thanh ra trên cấu hình tác giả thử. Micro trong được liệt kê là hỏng. Tác giả không cung cấp ma trận kết quả cho từng bản macOS, nên cần đối chiếu theo đúng build. Bản tham khảo đã đọc là commit `e6ef224`. [Hồ sơ thử nghiệm trên 20KK](https://github.com/Baio1977/Lenovo-ThinkPad-X1-Tablet-Gen3/blob/e6ef224fdbe0e5ceacde404f021f28cdcc49c36c/README.md) · [Cấu hình OpenCore tại cùng commit](https://github.com/Baio1977/Lenovo-ThinkPad-X1-Tablet-Gen3/blob/e6ef224fdbe0e5ceacde404f021f28cdcc49c36c/OC/Config.plist)

## Dữ liệu hiện có trên máy Razer

Gốc dự án là `/home/bently/razer-blade-tahoe`. Các đường dẫn ngắn trong hai bảng dưới đây tính từ thư mục này. Kho chính chiếm khoảng 8,6 GiB trên đĩa, ba worktree khoảng 2,0 GiB và thư mục backup khoảng 22 GiB theo `du`. Một số bản dùng chung inode hoặc có vùng trống trong ảnh đĩa, nên kích thước tệp và dung lượng vật lý có thể khác nhau.

| Đường dẫn | Nội dung và giá trị sử dụng |
|---|---|
| `downloads/com.apple.recovery.boot/` | Hai tệp Apple ở bảng SHA-256 bên dưới. Đây là Internet Recovery. Khi cài, máy cần tải tiếp dữ liệu từ Apple. Biên nhận (`~/razer-blade-tahoe/recovery/apple-receipt.json`) |
| `vendor/`, `manifests/` | 13 ZIP chứa OpenCore, kext và công cụ. Các manifest khóa phiên bản, nguồn tải và hash. Có thể tái sử dụng công cụ để dựng cấu hình riêng. Gói nền (`~/razer-blade-tahoe/manifests/materials.lock.json`) · Gói bổ sung (`~/razer-blade-tahoe/manifests/efi-extra.lock.json`) |
| `staging/EFI/` | Cây nguồn 24 tệp của Razer. Có `BOOT/BOOTX64.efi`, `OC/OpenCore.efi`, hai driver UEFI, hai SSDT, kext và `OC/config.template.plist`. Nguồn và hash từng tệp (`~/razer-blade-tahoe/efi-notes/sources.json`) |
| `private/EFI/`, `private/EFI-wifi/`, `private/EFI-internal/` | Ba liên kết đến EFI đã dựng có `OC/config.plist`. Bản cơ sở nạp OpenRuntime, OpenHfsPlus, Lilu, VirtualSMC, WhateverGreen và VoodooPS2 với plugin bàn phím. Bản Wi-Fi thêm AirportItlwm cho Intel 7260. Bản internal thêm Ext4Dxe để đọc Recovery trên ext4. Thiết kế EFI (`~/razer-blade-tahoe/efi-notes/README.md`) |
| `private/tsc-native-fwHKxSKj/trial-A/EFI/` | Bản thử riêng đã thêm CpuTscSync 1.1.2 sau Lilu để điều tra panic đồng hồ trên Razer. Khác với ba bản trên. Ghi nhận thử máy thật (`~/razer-blade-tahoe/efi-notes/NATIVE-TSC-TRIAL.md`) |
| `private/Razer-Tahoe-Recovery.img`, `private/Razer-Tahoe-Recovery-wifi.img` | Hai ảnh đĩa GPT đã đóng gói Recovery cùng EFI và định danh của Razer. Trên Lenovo, lấy **cặp BaseSystem rời** và dựng EFI theo máy đích. |
| `hardware/`, `private/hardware/`, `private/acpi/`, `private/firmware/` | Inventory Razer, DSDT và 10 SSDT OEM, namespace, dữ liệu firmware và bản sao phục hồi. Có nguồn DSL và AML cho EC, PLUG, cùng PNLF và RZDG tùy chọn. Phần cứng đã đo (`~/razer-blade-tahoe/hardware/INVENTORY.md`) · Kiểm chứng ACPI (`~/razer-blade-tahoe/hardware/ACPI_VERIFICATION.md`) |
| `private/smbios.plist`, `private/efi-builds/` | Bộ định danh và các lần dựng EFI của Razer. Khi dựng cho Lenovo, tạo định danh riêng. Bộ Razer dùng MacBookPro16,1 cho lần thử Tahoe. Cách dự án tạo EFI (`~/razer-blade-tahoe/scripts/materialize_efi.py`) |
| `optional/wifi/`, `downloads/postinstall/` | ZIP AirportItlwm Tahoe v2.4.0-alpha, commit `7204c69`, đã đối chiếu với PCI ID của **Intel 7260 trên Razer**. Gói OCLP 3.0.0-rc.5 được lưu cho phương án hậu cài HD 4600. Khả năng dùng Wi-Fi hoặc tăng tốc UHD 620 trên Lenovo phải kiểm riêng. Wi-Fi Razer (`~/razer-blade-tahoe/optional/wifi/README.md`) · Manifest OCLP (`~/razer-blade-tahoe/manifests/postinstall.lock.json`) |
| `private/uefi-test/`, `private/internal-test/`, `private/live-check/`, `efi-notes/`, `validation/` | Ảnh thử và log QEMU, kiểm tra ext4, ảnh chụp picker và cửa sổ Recovery, kết quả audit và quy trình kiểm Mint. Ảnh giao diện Recovery (`~/razer-blade-tahoe/efi-notes/kvm-tahoe-recovery.png`) · Nhật ký KVM (`~/razer-blade-tahoe/efi-notes/KVM.md`) |
| `downloads/live-support/`, `live-support/`, `private/disk-layout-YbE8JLJ7/`, `private/TAHOETGT-Recovery.txt` | GParted Live 1.8.1-6, kernel, initrd, cấu hình GRUB, tài liệu offline và sơ đồ ổ Razer ở thời điểm thử. Nhãn TAHOETGT, số sector và phân vùng 128 GiB là dữ liệu lịch sử của SSD Razer. Kế hoạch và các mốc đổi ổ (`~/razer-blade-tahoe/PLAN_AND_ROLLBACK.md`) |
| `docs/`, `templates/`, `scripts/`, `recovery/` | Quy trình gốc, cách đọc lỗi và kiểm EFI, script thu phần cứng, tải lại vật liệu, phục hồi ảnh Apple, tạo ảnh, backup và Git bundle. `collect_linux.py` và `audit_efi.py` dùng được cho bộ Lenovo. Các script `stage-internal-test.sh`, `switch-tsc-a.sh`, `build-recovery-image.sh` xây quanh cấu hình và quy trình Razer. Danh mục dự án (`~/razer-blade-tahoe/FILES.md`) · Lịch sử thử nghiệm (`~/razer-blade-tahoe/TASKS.md`) |

### Những bản nằm ngoài kho chính

| Vị trí | Đã thấy gì |
|---|---|
| `~/Downloads/Razer_Tahoe_Linux_Agent_Pack.zip` và thư mục cùng tên | Bộ bàn giao ban đầu, gồm tài liệu, script, manifest và 11 ZIP nền. SHA-256 của ZIP ngoài là `c82639eefd32bd8e7218187428a7d22ceedfcfeebb5bac3f5ead63657a59497a`. Manifest trong thư mục đã giải nén đạt. |
| `~/tahoe-worktrees/{efi,hardware,recovery}/` | Ba nhánh Git lần lượt ở `672fd08`, `f46f251`, `cc750da`. Có thêm tài liệu OpenCore, sample plist, thử HFS, ảnh VM và bản trích `recovery/private/SystemVersion.plist` ghi 26.6.2 / 25G83. |
| `~/Backups/razer-blade-tahoe/repo.git` | Bản Git bare cục bộ. Nhánh main của bản này ở `df1d10c`. Kho làm việc mới hơn, ở `b36562d` với 110 tệp do Git theo dõi và hai tệp còn sửa ngoài commit là `state.json` và `PLAN_AND_ROLLBACK.md`. |
| `~/Backups/razer-blade-tahoe/20261125-*/` | Bảy snapshot gồm Git bundle, `private-inputs.tar` và `SHA256SUMS`. Các mốc là `122655-9a8c698`, `123620-5f562cb`, `124130-68371b4`, `131626-3b448cf`, `131701-1abee0b`, `165329-15b0d2e`, `165402-6237c0f`. Cả 14 mục trong bảy manifest đều khớp. |
| `~/Backups/razer-blade-tahoe/preflight-20261125-1933/` | Có `project-after.bundle`, bản sao ESP, GPT, GRUB, dữ liệu Mint và biên bản thử phục hồi. Kiểm lại `TRANSFER.sha256` đạt 18/18 và `system/SHA256SUMS` đạt 9/9. Các bản này nằm trên cùng SSD với hệ điều hành. |
| `~/Backups/razer-blade-tahoe/tsc-native-fwHKxSKj/`, `oc-diagnostic-20261126-yQy5MOKy/` trong cùng thư mục cha | Backup ESP, plist trước thay đổi, `ocvalidate`, log kiểm cấu hình và dòng cuối của lần chạy Installer trên Razer. Trích log Installer (`~/Backups/razer-blade-tahoe/oc-diagnostic-20261126-yQy5MOKy/last-installer-log.txt`) |
| `/boot/gparted-razer/`, `/boot/grub/custom.cfg`, `~/live.cfg`, `~/Downloads/GParted-Live-Razer.html` | Bản ISO GParted trên hệ thống khớp hash của bản tải. Mục GRUB, liên kết đến cấu hình và hướng dẫn mở trên điện thoại thuộc quy trình Razer. |
| `/boot/efi`, `/com.apple.recovery.boot`, `/var/backups/razer-boot-20261127-002741-c0bb5emc/`, `/var/backups/razer-disk-20261127-002947-jjv62oh4/` | Phiên này thấy các thư mục nhưng quyền root giới hạn việc đọc nội dung. Biên nhận ngày 25/11 ghi đã chép EFI vào `/boot/efi/EFI/OC` và Recovery vào gốc ext4. Bản đang nằm trong ESP và Recovery ở gốc chưa được đọc lại trong lần kiểm kê này. |

Phạm vi kiểm kê gồm kho Git và tệp ngoài Git, các thư mục làm việc và tải xuống, backup, dấu vết triển khai hệ thống đọc được cùng phần nhật ký phiên liên quan đến dự án. Khi kiểm tra, hệ thống chỉ thấy một SSD vật lý. Báo cáo dẫn về nguồn cho các bản dump, backup và plist riêng. Giá trị serial, MLB, ROM, UUID và nội dung cá nhân trong bản sao Mint được giữ tại tệp gốc.

## Tệp nào đã được xác minh

| Tệp trong kho chính | Số byte | SHA-256 tính lại từ tệp |
|---|---:|---|
| `downloads/com.apple.recovery.boot/BaseSystem.dmg` | 960530321 | `edddd0d5869caaa12e29e6996a04f11590280580976a119dbd42c24fa62fe18e` |
| `downloads/com.apple.recovery.boot/BaseSystem.chunklist` | 3604 | `06f7c498f856341f467ba1faedf2717fb2c172ae0aff4658a1467cbf46b711f9` |
| `private/Razer-Tahoe-Recovery.img` | 1097859072 | `a13f954fc306e69ad0aa52d6a51a3e00b97cae30bc8913f59cd1a2ed5a9bf6f2` |
| `private/Razer-Tahoe-Recovery-wifi.img` | 1113587712 | `42762725786c43e3721013232fa09d353dfeca4cee8e2cb80539802e1e584aa5` |
| `downloads/postinstall/OpenCore-Patcher.pkg` | 967034737 | `0a604e738b83ca36a7392cad20e329057033122261db9dc4d8e9135fc5d8430c` |
| `downloads/live-support/gparted-live-1.8.1-6-amd64.iso` | 720371712 | `d789c38779f0d6f7026c12f44c2c52a04f66e28a1aea7d51f3045ad1bbf28411` |

Recovery mang mã sản phẩm Apple `140-93589`. Tôi đã chạy phép kiểm ảnh của `macrecovery.py` lấy từ ZIP OpenCore 1.0.8, đối chiếu hash của chính công cụ với `recovery/TOOL.sha256`, kiểm chữ ký RSA và từng khối của DMG. Hai ảnh đĩa Razer cũng khớp tệp `.img.sha256` đi kèm. Biên nhận tải từ Apple (`~/razer-blade-tahoe/recovery/apple-receipt.json`) · Hash dùng khi phục hồi (`~/razer-blade-tahoe/recovery/SHA256SUMS`)

Các ZIP đã đối chiếu trực tiếp với hai manifest gồm **OpenCore 1.0.8, Lilu 1.7.2, VirtualSMC 1.3.8, WhateverGreen 1.7.1, AppleALC 1.9.8, RestrictEvents 1.1.6, VoodooPS2Controller 2.3.7, CpuTscSync 1.1.2**, cùng **ProperTree** `51ed53dbe3c9`, **SSDTTime** `c804115fead7`, **GenSMBIOS** `9a446983ec0c`, **USBMap** `e07b6c0f19e8` và **OpCore-Simplify** `6241330430f1`. Kết quả là 13/13 ZIP và 24/24 tệp staging khớp. ZIP Wi-Fi tùy chọn cũng khớp SHA-256 `a5d098e6752592435c021aa6e8d08c64ee6aab9f2786660a6c72d7af1218fcf9`.

Tôi đã chạy lại `audit_efi.py` và `ocvalidate` 1.0.8 cho bốn **bản lưu trong workspace** gồm EFI cơ sở, Wi-Fi, internal và trial-A. Cả bốn đạt kiểm tra tệp và schema. Cấu hình trial-A có hash `09260ca7a333caaa8a8b75f2f21642d8c05850c04356ed9f892e17eccb072b24`, trùng bản ghi từ ESP ngày 26/11. Kết quả boot trên thiết bị được ghi riêng bên dưới.

## Dự án Razer đã đi đến đâu

| Mốc | Kết quả có bằng chứng |
|---|---|
| 25/11 · Máy ảo | QEMU/OVMF hiện picker. Lượt đầu chọn DMG lỗi `OCB: LoadImage failed - Unsupported`. Sau khi bật mục nạp `OpenHfsPlus.efi`, Apple booter đọc được kernel. QEMU/KVM sau đó hiển thị **Reinstall macOS Tahoe** và **Disk Utility**. VM dừng ở Recovery. Log và ảnh chụp (`~/razer-blade-tahoe/efi-notes/KVM.md`) |
| 25/11 · Razer thật | CPU i7-4702HQ, HD 4600, GTX 870M, Wi-Fi Intel 7260, audio ALC269VB và SSD Samsung 850 EVO SATA. Người dùng báo panic `Non-monotonic time` trên Darwin 25.6.0, rồi báo đã vào Recovery sau khi thêm CpuTscSync. Nguồn ghi rõ đây là quan sát của chủ máy. Ghi nhận lượt A (`~/razer-blade-tahoe/efi-notes/NATIVE-TSC-TRIAL.md`) · Trạng thái lưu trong dự án (`~/razer-blade-tahoe/state.json`) |
| 25–26/11 · Installer trên SSD | Sau khi thu nhỏ Linux, phân vùng thứ ba 128 GiB ban đầu mang nhãn FAT32 TAHOETGT. Lượt chẩn đoán sau đó ghi nhận APFS và đường boot `com.apple.installer/boot.efi`. Log cuối đi đến `EXITBS:START`. Chưa có nguyên nhân được xác nhận cho lần khởi động lại, cũng chưa có bằng chứng vào desktop macOS. Lịch sử triển khai (`~/razer-blade-tahoe/TASKS.md`) · Dòng cuối của log (`~/Backups/razer-blade-tahoe/oc-diagnostic-20261126-yQy5MOKy/last-installer-log.txt`) |
| 27/11 · Hoàn lại ổ cho Linux | Nhật ký phiên qua đêm 26–27/11 ghi đã xóa phân vùng macOS theo yêu cầu và mở rộng ext4. **Ngày 29/11**, `lsblk -b` trực tiếp chỉ thấy SSD Razer 500107862016 byte, `sda1` FAT/ESP 536870912 byte và `sda2` ext4 499569925632 byte gắn ở `/`. Phân vùng APFS 128 GiB đã được thu hồi. Hai tệp `state.json` và `PLAN_AND_ROLLBACK.md` trong kho dừng ở mốc cũ hơn. |

## Những phần phải xác định trên Lenovo

| Thành phần | Có căn cứ đến đâu | Cần lấy từ máy đích |
|---|---|---|
| Model và BIOS | Lenovo ghi 20KJ/20KK thuộc dòng Tablet Gen 3. Máy tham khảo 20KK ghi BIOS 1.51. | Machine Type Model đầy đủ, tên model, phiên bản BIOS và trạng thái Secure Boot. |
| CPU, RAM, màn hình | Bạn cung cấp i5-8250U, 8 GB, UHD 620. SKU Lenovo 20KJ0003UE có màn cảm ứng 13 inch 3000 × 2000. i5-8250U thuộc Kaby Lake Refresh. | PCI ID thực của iGPU, đường eDP, trạng thái tăng tốc Metal, độ sáng và hình ra USB-C khi thử. Chọn framebuffer sau khi đối chiếu PCI ID. [Hướng dẫn Kaby Lake-R của Dortania](https://dortania.github.io/OpenCore-Install-Guide/config-laptop.plist/kaby-lake.html) |
| SSD | SKU đối chiếu dùng NVMe M.2. Người thử 20KK ghi nhận vấn đề tương thích SSD. Chưa có cơ sở kết luận phải thay ổ của bạn. | Model, firmware, dung lượng và sơ đồ phân vùng. Trong Recovery mở Disk Utility, chọn **View → Show All Devices** để đối chiếu ổ vật lý. |
| Wi-Fi, Bluetooth và mạng cài | SKU Lenovo và máy 20KK tham khảo đều ghi Intel 8265. Bản cấu hình Sequoia của tác giả bật `AirportItlwm_Sequoia.kext`. | PCI/USB ID card đang gắn. Trong Recovery kiểm nhận IP, DNS và kết nối được máy chủ Apple, hoặc thử adapter USB Ethernet đã được bản Recovery đó nhận. |
| Bàn phím rời, TrackPoint, trackpad, cảm ứng và bút | Trên máy tham khảo, bàn phím và trackpad đi qua USB. Cấu hình bật `VoodooI2C.kext` và `VoodooI2CHID.kext`. | Ghi USB VID:PID của bàn phím khi gắn/tháo, HID/ACPI ID của digitizer, rồi thử tap, click, di chuyển, bút và gắn lại cover trong lần boot đầu. |
| Âm thanh | Tác giả 20KK báo codec ALC295 và lỗi micro trong. Razer có codec ALC269VB. | Codec, subsystem ID và kết quả thử riêng loa, jack tai nghe, mic. Chọn layout theo codec thực. |
| EC, pin, USB-C/Thunderbolt, camera, sleep | Kho tham khảo có `SSDT-Thinkpad_X1Tablet_3Gen.aml` và SysReport của BIOS 1.51. | Lấy ACPI OEM, map cả hai cổng USB-C với thiết bị USB 2/3, ghi đường bus của camera/Bluetooth. Sau boot kiểm sạc, phần trăm pin, camera, sleep/wake và thiết bị sau khi tháo/lắp. [Cây tệp của cấu hình 20KK](https://github.com/Baio1977/Lenovo-ThinkPad-X1-Tablet-Gen3/tree/e6ef224fdbe0e5ceacde404f021f28cdcc49c36c) |

### Thu bằng chứng nhanh trên chính ThinkPad

Trên **Windows**, mở PowerShell và lấy ba dòng thông tin đầu tiên. Chúng đủ để phân biệt Tablet/Carbon và tra đúng SSD.

```powershell
Get-CimInstance Win32_ComputerSystemProduct | Select-Object Name, Version
Get-CimInstance Win32_BIOS | Select-Object SMBIOSBIOSVersion
Get-PhysicalDisk | Select-Object FriendlyName, FirmwareVersion, BusType, Size
```

Trên **Linux hoặc Linux Live**, có thể đọc mã máy, BIOS, ổ, PCI, USB và nguồn nhập trực tiếp. Dòng codec chỉ có kết quả nếu driver HDA đã công bố codec.

```bash
cat /sys/class/dmi/id/product_name /sys/class/dmi/id/product_version /sys/class/dmi/id/bios_version
lsblk -d -o NAME,MODEL,REV,SIZE,TRAN
lspci -nnk
lsusb
cat /proc/bus/input/devices
grep -HE '^(Codec|Vendor Id|Subsystem Id):' /proc/asound/card*/codec* 2>/dev/null
```

Để lấy cả bảng ACPI, chép `scripts/collect_linux.py` từ dự án sang ThinkPad. Chạy hai lệnh sau từ thư mục chứa script trên Lenovo. Script ghi một thư mục kết quả có `inventory.json`, `SUMMARY.md` và `acpi/`. Tiền tố tên thư mục `razer-` được viết cố định trong script, còn dữ liệu lấy từ máy đang chạy. Xem trường trạng thái của từng lệnh để nhận biết thiết bị hoặc tiện ích chưa đọc được. Mã nguồn collector (`~/razer-blade-tahoe/scripts/collect_linux.py`)

```bash
sudo -v
python3 ./collect_linux.py --out "$HOME/Documents/X1-Tablet-inventory" --sudo-readonly --acpi
```

### Lượt thử đầu

1. Xác nhận MTM, SSD và phiên bản macOS muốn dùng. Với Sequoia, lấy Recovery tương ứng qua `Utilities/macrecovery/macrecovery.py` trong gói OpenCore và ghi lại phiên bản/build thực nhận. Với Tahoe 25G83, dùng cả hai tệp trong `downloads/com.apple.recovery.boot/`. [Cách lấy Recovery theo phiên bản trên Linux](https://dortania.github.io/OpenCore-Install-Guide/installer-guide/linux-install.html)
2. Lập EFI riêng cho Lenovo trên USB thử. Dùng `Docs/Sample.plist` và `Utilities/ocvalidate/ocvalidate.linux` cùng phiên bản OpenCore. Đối chiếu ACPI, iGPU, input và Wi-Fi với inventory Lenovo. Đặt `EFI/BOOT/BOOTX64.EFI`, `EFI/OC/OpenCore.efi`, `EFI/OC/config.plist` và cây kext/driver đã kiểm tra trên USB. Đặt thư mục `com.apple.recovery.boot/` ở gốc volume Recovery.
3. Dùng menu boot một lần để vào USB. Trong Recovery kiểm bốn việc trước khi phân vùng: điều khiển được bàn phím/con trỏ, nhận đúng SSD, có mạng tới Apple và quay lại được hệ điều hành hiện có. Với Tahoe nên có sẵn thiết bị nhập USB ngoài để kiểm tra riêng lỗi cảm ứng/trackpad đã được báo trên 20KK.
4. Khi đã cài được macOS, ghi build và kết quả Metal, sleep/wake, pin, âm thanh, USB-C, Wi-Fi, Bluetooth, cover và bút. Hiện chưa có lần boot thử, kết quả cài hay phép đo nào trên chiếc Lenovo của VXNQR.
