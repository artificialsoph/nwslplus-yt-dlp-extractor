# yt-dlp NWSL+ extractor plugin

This repo provides a `yt-dlp` extractor plugin for NWSL Plus videos at `plus.nwslsoccer.com`.

Test URL used for development:

- `https://plus.nwslsoccer.com/video/935716`

## Requirements

- Python 3.9+
- `yt-dlp` (plugin must be installed in the same Python environment as `yt-dlp`)
- NWSL+ account credentials in `~/.netrc`

Example `~/.netrc` entry:

```netrc
machine plus.nwslsoccer.com
  login YOUR_EMAIL
  password YOUR_PASSWORD
```

## Install

### Option 1: install from your GitHub repo (recommended)

After you push this repo to GitHub:

```bash
python3 -m pip install "git+https://github.com/<you>/<repo>.git"
```

If `yt-dlp` is installed with `pipx`:

```bash
pipx inject yt-dlp "git+https://github.com/<you>/<repo>.git"
```

### Option 2: local editable install

From this repo:

```bash
python3 -m pip install -e .
```

## Usage

List formats:

```bash
yt-dlp -F "https://plus.nwslsoccer.com/video/935716"
```

Download:

```bash
yt-dlp "https://plus.nwslsoccer.com/video/935716"
```

## Notes

- The extractor reuses `yt-dlp`'s IMG Gaming base extractor with realm `dce.nwsl`.
- If you prefer a different netrc machine name (for example `nwslplus`), update `_NETRC_MACHINE` in `yt_dlp_plugins/extractor/nwslplus.py` and your `~/.netrc` accordingly.
