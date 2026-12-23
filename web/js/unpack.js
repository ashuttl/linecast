// A worker: an image sheet in, one byte per point out, frame after frame.
onmessage = async ({ data: { id, url, w, h, n, cols } }) => {
  try {
    const r = await fetch(url);
    if (!r.ok) throw new Error(r.status);
    const image = await createImageBitmap(await r.blob(), { colorSpaceConversion: "none", premultiplyAlpha: "none" });
    const out = new Uint8Array(w * h * n);
    const cv = new OffscreenCanvas(cols * w, h), c = cv.getContext("2d", { willReadFrequently: true });
    for (let row = 0; row * cols < n; row++) {
      c.drawImage(image, 0, row * h, cols * w, h, 0, 0, cols * w, h);
      const px = c.getImageData(0, 0, cols * w, h).data;
      for (let k = 0; k < cols && row * cols + k < n; k++) {
        let o = (row * cols + k) * w * h;
        for (let y = 0; y < h; y++) for (let i = (y * cols * w + k * w) * 4, e = i + w * 4; i < e; i += 4) out[o++] = px[i];
      }
    }
    image.close();
    postMessage({ id, out }, [out.buffer]);
  } catch (e) { postMessage({ id, error: String(e) }); }
};
