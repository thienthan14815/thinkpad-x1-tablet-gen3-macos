#!/usr/bin/env python3
"""Materialize the ThinkPad recovery EFI locally, with a persistent private identity."""
import argparse
import fcntl
import hashlib
import io
import json
import os
from pathlib import Path
import plistlib
import secrets
import shutil
import subprocess
import tempfile
import urllib.request
import uuid
import zipfile

ROOT = Path(__file__).resolve().parent
PRIVATE = ROOT / "private"
APPLE = "7C436110-AB2A-4BBB-A880-FE41995C9F82"
MODEL = "MacBookPro16,2"
PINS = json.loads((ROOT / "sources.json").read_text())


def fetch(name):
    pin = PINS[name]
    cache = PRIVATE / "downloads" / pin["sha256"]
    cache.parent.mkdir(exist_ok=True)
    if not cache.exists():
        with urllib.request.urlopen(pin["url"], timeout=90) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != pin["sha256"]:
            raise ValueError(f"{name}: upstream bytes differ from lock")
        cache.write_bytes(data)
    data = cache.read_bytes()
    if hashlib.sha256(data).hexdigest() != pin["sha256"]:
        raise ValueError(f"{name}: cached file differs from lock")
    return data


def write(dest, data):
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)


def bundle(repo, member, out):
    with zipfile.ZipFile(io.BytesIO(fetch(repo))) as archive:
        for filename in archive.namelist():
            if filename.startswith(member + "/") and not filename.endswith("/"):
                relative = Path(filename).relative_to(member)
                if ".." in relative.parts:
                    raise ValueError(filename)
                write(out / relative, archive.read(filename))
    info = plistlib.loads((out / "Contents/Info.plist").read_bytes())
    executable = "Contents/MacOS/" + info["CFBundleExecutable"]
    if not (out / executable).is_file():
        raise ValueError(executable)
    return dict(Arch="x86_64", BundlePath=out.name, Comment=repo, Enabled=True,
                ExecutablePath=executable, MinKernel="25.0.0", MaxKernel="25.99.99",
                PlistPath="Contents/Info.plist")


def get_identity(oc):
    path = PRIVATE / "identity.plist"
    if path.exists():
        ident = plistlib.loads(path.read_bytes())
        if ident["SystemProductName"] != MODEL:
            raise ValueError("Saved identity has a different SMBIOS model")
        return ident
    generator = PRIVATE / "macserial.linux"
    write(generator, oc.read("Utilities/macserial/macserial.linux"))
    generator.chmod(0o700)
    result = subprocess.check_output([generator, "-g", "-m", MODEL, "-n", "1"], text=True)
    serial, mlb = result.strip().split(" | ")
    rom = b'\x02' + secrets.token_bytes(5)
    ident = dict(SystemProductName=MODEL, SystemSerialNumber=serial, MLB=mlb,
                 SystemUUID=str(uuid.uuid4()).upper(), ROM=rom)
    tmp = PRIVATE / "identity.tmp"
    tmp.write_bytes(plistlib.dumps(ident))
    tmp.replace(path)
    return ident


def materialize(efi, vesa):
    ocdir = efi / "OC"
    with zipfile.ZipFile(io.BytesIO(fetch("OpenCorePkg"))) as archive:
        cfg = plistlib.loads(archive.read("Docs/Sample.plist"))
        for item in ("BOOT/BOOTx64.efi", "OC/OpenCore.efi"):
            write(efi / item, archive.read("X64/EFI/" + item))
        drivers = []
        for name in ("OpenRuntime", "OpenHfsPlus", "Ext4Dxe"):
            filename = name + ".efi"
            write(ocdir / "Drivers" / filename, archive.read("X64/EFI/OC/Drivers/" + filename))
            drivers.append(dict(Arguments="", Comment="", Enabled=True, HideVerbose=False,
                                LoadEarly=False, Path=filename))
        ident = get_identity(archive)
        validator = PRIVATE / "ocvalidate.linux"
        write(validator, archive.read("Utilities/ocvalidate/ocvalidate.linux"))
        validator.chmod(0o700)

    donor = plistlib.loads(fetch("board"))
    for key in list(cfg):
        if key.startswith("#"):
            del cfg[key]
    cfg["NVRAM"]["Add"][APPLE].pop("#INFO (prev-lang:kbd)", None)
    cfg["ACPI"] = donor["ACPI"]
    for patch in cfg["ACPI"]["Patch"]:
        if patch["Find"] == b"\x08_PRW":
            patch.update(Base=r"\_SB.PCI0.XHC", Count=1)
    write(ocdir / "ACPI" / cfg["ACPI"]["Add"][0]["Path"], fetch("ssdt"))
    for name in ("Booter", "Kernel", "UEFI"):
        cfg[name]["Quirks"].update(donor[name]["Quirks"])
    for name, keys in (("Booter", ["MmioWhitelist", "Patch"]),
                       ("Kernel", ["Block", "Force", "Patch"]),
                       ("Misc", ["Entries", "Tools"]),
                       ("UEFI", ["ReservedMemory", "Unload"])):
        for key in keys:
            cfg[name][key] = []
    cfg["DeviceProperties"] = donor["DeviceProperties"]
    cfg["UEFI"]["Drivers"] = drivers
    cfg["UEFI"]["Output"].update(Resolution="Max", UIScale=2)
    cfg["UEFI"]["Audio"]["AudioSupport"] = False
    cfg["Misc"]["Boot"].update(PickerMode="Builtin", HideAuxiliary=False, Timeout=0,
                               LauncherOption="Disabled")
    cfg["Misc"]["Security"].update(SecureBootModel="Disabled", DmgLoading="Signed", ScanPolicy=0,
                                   AllowSetDefault=False, Vault="Optional")
    cfg["Misc"]["Debug"].update(Target=67, DisplayLevel=2147483650, DisableWatchDog=True, AppleDebug=True,
                                ApplePanic=True, SysReport=False)
    cfg["PlatformInfo"]["UpdateSMBIOSMode"] = "Custom"
    cfg["PlatformInfo"]["Generic"].update(ident)
    cfg["Kernel"]["Quirks"]["DisableIoMapper"] = True
    cfg["Kernel"]["Add"] = []
    for repo, member in (("Lilu", "Lilu.kext"),
                         ("VirtualSMC", "Kexts/VirtualSMC.kext"),
                         ("WhateverGreen", "WhateverGreen.kext"),
                         ("ECEnabler", "ECEnabler.kext"),
                         ("VirtualSMC", "Kexts/SMCBatteryManager.kext"),
                         ("itlwm", "AirportItlwm.kext")):
        out = ocdir / "Kexts" / Path(member).name
        cfg["Kernel"]["Add"].append(bundle(repo, member, out))
    usb_map = "ThinkPadUSBMap.kext"
    shutil.copytree(ROOT / usb_map, ocdir / "Kexts" / usb_map)
    cfg["Kernel"]["Add"].append(dict(
        Arch="x86_64", BundlePath=usb_map, Comment="ThinkPad 20KK USB ports for Tahoe",
        Enabled=True, ExecutablePath="", MinKernel="25.0.0", MaxKernel="25.99.99",
        PlistPath="Contents/Info.plist"))
    cfg["NVRAM"]["Add"][APPLE].update({
        "boot-args": "-v keepsyms=1 debug=0x100" + (" -igfxvesa" if vesa else ""),
        "csr-active-config": bytes(4), "prev-lang:kbd": b"en-US:0"})
    cfg["NVRAM"]["Delete"][APPLE] = ["boot-args", "csr-active-config"]
    config = ocdir / "config.plist"
    write(config, plistlib.dumps(cfg, sort_keys=False))
    subprocess.run([validator, config], check=True)
    for name in ("ACPI", "Drivers", "Kexts"):
        if not any((ocdir / name).iterdir()):
            raise ValueError(f"Empty {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vesa", action="store_true", help="make separate diagnostic EFI for a black display")
    args = parser.parse_args()
    os.umask(0o077)
    PRIVATE.mkdir(exist_ok=True, mode=0o700)
    with (PRIVATE / "build.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        releases = PRIVATE / "builds"
        releases.mkdir(exist_ok=True)
        build = Path(tempfile.mkdtemp(prefix="trial-", dir=releases))
        try:
            materialize(build / "EFI", args.vesa)
        except BaseException:
            shutil.rmtree(build)
            raise
        dest = PRIVATE / ("EFI-vesa" if args.vesa else "EFI")
        temp_link = build / "current.link"
        temp_link.symlink_to((build / "EFI").relative_to(PRIVATE), target_is_directory=True)
        temp_link.replace(dest)
        print(dest)


if __name__ == "__main__":
    main()
