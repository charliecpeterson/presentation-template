# Reusable personal photos

Photos I tend to reuse across talks, kept here so I don't have to track them
down in old repos each time. Reference with `<img src="assets/personal/...">`.

| File                 | What                                  | Typical use            |
|----------------------|---------------------------------------|------------------------|
| `cat-padfoot.jpg`    | Black cat (Padfoot)                   | Closing / "Questions?" |
| `cat-orange.jpg`     | Ginger cat by the monitor             | Closing slide          |
| `cats-two.jpg`       | Two cats on the desk while I work     | Closing slide          |
| `hedgehog-quill.jpg` | Hedgehog (Quill)                      | Closing / aside        |
| `charlie.png`        | Me at a poster session                | About / title / bio    |

Before adding a photo, strip its metadata and cap it at 1600px on the long
edge. Phone photos carry GPS coordinates, and `self-contained` embeds the file,
metadata included, in every rendered deck:

```bash
magick in.jpg -auto-orient -resize '1600x1600>' -strip -quality 86 out.jpg
```

The closing slide in `template.qmd` shows `cat-orange.jpg` as the default —
swap it for any of these or remove it.
