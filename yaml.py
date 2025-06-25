"""Minimal YAML parser for tests."""

def safe_load(stream):
    """Parse a very small subset of YAML used in tests."""
    if hasattr(stream, 'read'):
        lines = stream.read().splitlines()
    else:
        lines = str(stream).splitlines()

    def parse_block(index, indent):
        obj = None
        i = index
        while i < len(lines):
            raw = lines[i]
            if not raw.strip() or raw.lstrip().startswith('#'):
                i += 1
                continue
            cur_indent = len(raw) - len(raw.lstrip(' '))
            if cur_indent < indent:
                break
            line = raw.strip()
            if line.startswith('- '):
                if obj is None:
                    obj = []
                elif not isinstance(obj, list):
                    break
                line = line[2:].strip()
                if not line:
                    i, val = parse_block(i + 1, cur_indent + 2)
                    obj.append(val)
                elif ':' in line:
                    key, rest = line.split(':', 1)
                    key = key.strip()
                    rest = rest.strip()
                    if rest:
                        obj.append({key: rest})
                        i += 1
                    else:
                        i, val = parse_block(i + 1, cur_indent + 2)
                        obj.append({key: val})
                else:
                    obj.append(line)
                    i += 1
            else:
                if obj is None:
                    obj = {}
                elif not isinstance(obj, dict):
                    break
                if ':' in line:
                    key, rest = line.split(':', 1)
                    key = key.strip()
                    rest = rest.strip()
                    if rest:
                        obj[key] = rest
                        i += 1
                    else:
                        i, val = parse_block(i + 1, cur_indent + 2)
                        obj[key] = val
                else:
                    i += 1
        return i, obj

    _, data = parse_block(0, 0)
    return data

__all__ = ['safe_load']
