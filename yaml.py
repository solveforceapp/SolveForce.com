"""Minimal YAML parser for tests."""

def safe_load(stream):
    """Parse a very small subset of YAML used in tests."""
    if hasattr(stream, 'read'):
        content = stream.read()
    else:
        content = stream
    data = {}
    current = None
    for line in content.splitlines():
        line = line.rstrip()
        if not line or line.lstrip().startswith('#'):
            continue
        if ':' not in line:
            continue
        if line[0].isspace():
            # sub-key
            if current is None:
                continue
            subkey, val = line.strip().split(':', 1)
            data[current][subkey.strip()] = val.strip()
        else:
            key, val = line.split(':', 1)
            key = key.strip()
            val = val.strip()
            if val:
                data[key] = val
                current = None
            else:
                data[key] = {}
                current = key
    return data

__all__ = ['safe_load']
