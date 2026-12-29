"""Offline cross-reference checks for the active notebook."""

import unittest

from scripts.check_links import anchors, check_links, destinations


class LinkTest(unittest.TestCase):
    def test_examples_are_not_dependencies(self):
        doc = """
[real](file.md#here)
~~~text
[example](missing.md)
~~~
`[example](missing.md)` $[T](x)$
<!-- [concealed](missing.md) -->
$$
[x](y)
$$
[`proof`](proof.md)
[local]: <file with spaces.md#header>
"""
        self.assertEqual(destinations(doc), [
            "file.md#here", "proof.md", "file with spaces.md#header",
        ])

    def test_local_anchor_conventions(self):
        doc = """# P01.1 · A `quoted` claim
## Same
## Same
## [See](notes.md) also
```sh
# Not a heading
```
<a id="explicit"></a>
"""
        self.assertEqual(anchors(doc), {
            "p011--a-quoted-claim", "same", "same-1", "see-also", "explicit",
        })

    def test_snapshot_paths_and_anchors(self):
        files = {
            "main.md": b"# Intro\n[see](#intro) [sub](sub/) [file](sub/a%20b.md#ok) "
                       b"[web](https://example.org/a(b))",
            "sub/a b.md": b"# Ok\n[back](../main.md) [planned](../planned.md)",
        }
        self.assertEqual(check_links(files, files, {"planned.md"}), [])
        self.assertEqual(check_links(files, files), ["sub/a b.md: missing ../planned.md"])

    def test_missing_and_out_of_scope_destinations(self):
        files = {"doc.md": b"[a](gone) [b](#gone) [c](../outside) [d](/private) "
                           b"[e](file:///private) [f](%2e%2e/private)"}
        errors = check_links(files, files)
        self.assertEqual(len(errors), 6, errors)
        self.assertIn("doc.md: missing anchor #gone", errors)
        self.assertIn("doc.md: missing gone", errors)
