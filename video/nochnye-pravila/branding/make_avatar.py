"""Channel avatar 800x800: «his» eyes behind the frosted window, from the hook still."""
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw
import numpy as np
im = Image.open('ep01/stills/window_hook.png').convert('RGB'); W, H = im.size
s = int(W * 0.62); cx, cy = int(W * 0.62 + s * 0.11), int(H * 0.36)
a = im.crop((cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2)).resize((800, 800), Image.LANCZOS)
a = ImageEnhance.Contrast(a).enhance(1.25)
f = np.asarray(a, np.float32)
yy, xx = np.mgrid[0:800, 0:800]; r = np.sqrt((xx - 400) ** 2 + (yy - 400) ** 2) / 400
f *= (1 - 0.65 * r.clip(0, 1) ** 2)[..., None]          # round vignette for the circle crop
glow = Image.fromarray(f.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))
g = np.asarray(glow, np.float32); mask = (g.mean(2) > 120)[..., None]
f = f + np.where(mask, g * 0.6, 0)                      # eyes bloom
Image.fromarray(f.clip(0, 255).astype(np.uint8)).save('branding/avatar.png')
print('ok')
