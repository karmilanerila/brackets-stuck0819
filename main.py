import os

def main():
    names = os.listdir("/input")
    src = None
    for n in names:
        if n.endswith(".in"):
            src = n
            break
    if src is None:
        src = names[0]
    with open("/input/" + src, "rb") as f:
        data = f.read()
    # Keep only bracket bytes and LF; UTF-8 multibyte never contains them.
    keep = b"()[]{}"
    table = bytes.maketrans(b"", b"")
    delete = bytes(b for b in range(256) if b not in keep and b != 10)
    data = data.translate(table, delete)
    out = []
    stack = []
    ok = True
    match = {41: 40, 93: 91, 125: 123}
    push = stack.append
    pop = stack.pop
    for c in data:
        if c == 10:
            out.append(b"true\n" if ok and not stack else b"false\n")
            if stack:
                stack.clear()
            ok = True
        elif ok:
            m = match.get(c)
            if m is None:
                push(c)
            elif stack and stack[-1] == m:
                pop()
            else:
                ok = False
    # A trailing line without LF (brief promises trailing LF; handle anyway
    # only when bytes remain after the last LF in the filtered stream is
    # ambiguous, so rely on the brief: nothing extra is emitted).
    os.makedirs("/output", exist_ok=True)
    dst = src[:-3] + ".out" if src.endswith(".in") else src + ".out"
    with open("/output/" + dst, "wb") as f:
        f.write(b"".join(out))

if __name__ == "__main__":
    main()
