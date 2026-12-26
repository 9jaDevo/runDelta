"""Stream payloads through a bounded preview and a full-content digest."""

import hashlib

PREVIEW = 32 * 1024


def capture(stream, mirror=None):
    digest = hashlib.sha256()
    preview = bytearray()
    size = 0
    read = getattr(stream, "read1", stream.read)
    while chunk := read(65536):
        size += len(chunk)
        digest.update(chunk)
        preview.extend(chunk[:PREVIEW - len(preview)])
        if mirror is not None:
            try:
                mirror.write(chunk)
                mirror.flush()
            except OSError:
                mirror = None
    text = None if b"\0" in preview else preview.decode("utf-8", errors="replace")
    return {"size": size, "digest": digest.hexdigest(), "text": text, "truncated": size > PREVIEW}
