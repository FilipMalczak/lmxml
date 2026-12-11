def to_lmxml(data):
    """Convert a dict/list/primitive into simple XML text."""
    return "\n".join(_lmxml_lines(data))


def _single_line(item):
    """Render an unnamed child; return its text if it fits on one physical line."""
    lines = _lmxml_lines(item, key=None, indent=0)
    if len(lines) == 1 and "\n" not in lines[0]:
        return lines[0]
    return None


def _lmxml_lines(data, key=None, indent=0):
    """
    Internal recursive generator.
    - data: any JSON-like value
    - key: optional XML tag name
    """
    pad = "  " * indent
    lines = []

    # ---- PRIMITIVES ---------------------------------------------------------
    if not isinstance(data, (dict, list)):
        if key is None:
            # top-level primitive: value only
            lines.append(str(data))
            return lines

        if isinstance(data, str) and "\n" in data:
            # multiline primitive
            lines.append(f"{pad}<{key}>")
            lines.append(data)
            lines.append(f"{pad}</{key}>")
        else:
            lines.append(f"{pad}<{key}>{data}</{key}>")
        return lines

    # ---- DICT ---------------------------------------------------------------
    if isinstance(data, dict):
        if key is None:
            # top-level dict: emit children only
            for k, v in data.items():
                lines.extend(_lmxml_lines(v, key=k, indent=indent))
            return lines

        # dict inside a tag
        lines.append(f"{pad}<{key}>")
        for k, v in data.items():
            lines.extend(_lmxml_lines(v, key=k, indent=indent + 1))
        lines.append(f"{pad}</{key}>")
        return lines

    # ---- LIST ---------------------------------------------------------------
    if isinstance(data, list):
        if key is None:
            lines.append(f"{pad}<list>")
            ind = 2
        else:
            lines.append(f"{pad}<{key}>")
            lines.append(f"{pad}  <list>")
            ind = 3
        rendered = [_single_line(item) for item in data]
        item_pad = pad + "    "
        if all(r is not None for r in rendered):
            if data and all(isinstance(item, dict) and len(item) == 1 for item in data):
                # every item is a single-line one-key dict: use its key as the tag
                for i, item in enumerate(data):
                    ((k, v),) = item.items()
                    lines.append(f'{item_pad}<{k} index="{i}">{_single_line(v)}</{k}>')
            else:
                # every item fits on one line: emit raw markdown bullets
                lines.extend(f"- {r}" for r in rendered)
        else:
            for i, item in enumerate(data):
                if isinstance(item, (dict, list)):
                    # nested structure as separate <item>
                    lines.append(f"{item_pad}<item index=\"{i}\">")
                    lines.extend(_lmxml_lines(item, key=None, indent=indent + ind))
                    lines.append(f"{item_pad}</item>")
                else:
                    # primitive
                    if isinstance(item, str) and "\n" in item:
                        lines.append(f"{item_pad}<item index=\"{i}\">")
                        lines.append(item)
                        lines.append(f"{item_pad}</item>")
                    else:
                        lines.append(f"{item_pad}<item index=\"{i}\">{item}</item>")
        if key is None:
            lines.append(f"{pad}</list>")
        else:
            lines.append(f"{pad}  </list>")
            lines.append(f"{pad}</{key}>")
        return lines

    raise TypeError("Unsupported type")