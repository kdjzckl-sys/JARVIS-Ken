# vendor/

Drop `libspeexdsp-1.dll` here (Windows) — or `libspeexdsp.so.1` / `libspeexdsp.1.dylib` for Linux/macOS — to enable acoustic echo cancellation.

`aec.py` searches this directory first before falling back to the system loader path.

## Windows — quickest path

```powershell
git clone https://github.com/microsoft/vcpkg
cd vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg install speexdsp:x64-windows
copy installed\x64-windows\bin\libspeexdsp-1.dll <repo>\jarvis-voice\vendor\
```

Or grab a prebuilt from the MSYS2 mirror (`mingw-w64-x86_64-speexdsp`) and copy `libspeexdsp-1.dll` out of `mingw64/bin/`.

## Linux / macOS

```bash
# Debian / Ubuntu
sudo apt install libspeexdsp1

# macOS
brew install speex
```

System loader picks up the library — no vendor copy needed.

## Verify

Set `aec.enabled: true` in `config.yaml`, then:

```powershell
python -m jarvis_voice.main --once
```

Look for `AEC online — frame=320 samples (20ms)...` in the log. If you see `libspeexdsp not found — AEC disabled.`, the DLL isn't on the search path.

## Licensing

speexdsp is BSD-3-Clause. Vendoring the DLL is fine; just keep a copy of the LICENSE alongside it if you redistribute the repo.
