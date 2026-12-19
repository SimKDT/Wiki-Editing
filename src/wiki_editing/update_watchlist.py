from pathlib import Path

OLD_WATCHLIST_FILE = Path("watchlist.wt")
CURRENT_WATCHLIST_FILE = Path("current_watchlist.wt")
NEW_WATCHLIST_FILE = Path("new_watchlist.wt")

old_ctt = OLD_WATCHLIST_FILE.read_text()
current_ctt = CURRENT_WATCHLIST_FILE.read_text()

old_split = old_ctt.splitlines()
current_split = current_ctt.splitlines()

# sort alphabetically
# but namespaces ('User:', 'PZwiki:') need to be sorted separately
# with the following order
namespaces = [
    'User',
    'PZwiki',
    'File',
    'MediaWiki',
    'Template',
    'Category',
    'Module',
]

def sort_key(title):
    """Sort plain titles first, followed by configured namespace sections."""
    if ':' in title:
        namespace, page_title = title.split(':', 1)
        try:
            namespace_index = namespaces.index(namespace)
        except ValueError:
            namespace_index = len(namespaces)
            namespace = namespace.lower()
        else:
            namespace = namespace.lower()
        return (1, namespace_index, namespace, page_title.lower())
    return (0, 0, '', title.lower())

# sort old
old_split = sorted(set(old_split), key=sort_key)
OLD_WATCHLIST_FILE.write_text("\n".join(old_split))

new = list(set(current_split) | set(old_split))



new = sorted(set(new), key=sort_key)
NEW_WATCHLIST_FILE.write_text("\n".join(new))