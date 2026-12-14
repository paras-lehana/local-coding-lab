# HotRod packing and the E: reserve

The standard **12.50 GiB** disk reserve is restored. The latest
observation found **12.65 GiB** free. The HotRod pack still needs
roughly **1.31 GiB** more before tokenizer and temporary
files. The ongoing LFM3 CPU trial can satisfy its disk check again.

| Operation | Exact scope | File allocation reclaimed | Change in whole-volume free space |
|---|---|---:|---:|
| NTFS compression | Inactive Prism CUDA library | 301.33 MiB | -536.00 MiB |
| Published preview cleanup | 655 independent generated copies | 312.94 MiB | +313.30 MiB |

The compressed DLL reopened with the same SHA-256 and file record. The
inventory retained 11 linked paths backed by six distinct NTFS file
records. Compressing one of those records would affect its other
names. Disk-wide free space fell in the compression interval, even as
the measured DLL allocation fell. The cause of the drive-wide change
remains unverified.
[Microsoft NTFS compression API](https://learn.microsoft.com/en-us/windows/win32/api/winioctl/ni-winioctl-fsctl_set_compression)

Every removed preview copy matched a retained worktree file and a
committed Git object. After release, **332 distinct Git blobs**
were independently checked again. A disposable restore reproduced the
committed bytes, a changed-digest check rejected removal, and the exact
disposable copy was released by its exclusive Windows file handle.
The two newest rehearsal scopes remain available for the current
analysis. [Microsoft file-disposition API](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-setfileinformationbyhandle)

The existing LFM3 observer had **335** samples at this check
with **4.04 GiB** peak and **3.68 GiB** latest
available RAM. It needs **5.25 GiB** and had zero admissions. File
recovery addresses the disk requirement. The packer, Windows build,
and model comparison retain their separate resource and evidence
requirements.
[Exact measurements](2026-12-14-hotrod-disk-reserve-recovery.json)
· [Pinned HotRod pack preflight](2026-12-14-hotrod-qwen4-windows-packer-preflight.md)
