# Local source corpus

This directory is intentionally empty in the public repository.

Run the downloader to create a local corpus:

```powershell
$env:PYTHONUTF8 = '1'
python '.\scripts\download_mao_sources.py' --out '.\sources\originals'
```

Generated files are ignored by Git:

```text
manifest.json
raw-html/
text/
```

