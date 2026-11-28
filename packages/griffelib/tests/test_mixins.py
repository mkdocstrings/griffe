# SPDX-License-Identifier: ISC
#
# Copyright (c) 2021, Timothée Mazzucotelli and contributors
#
# Permission to use, copy, modify, and/or distribute this software for any
# purpose with or without fee is hereby granted, provided that the above
# copyright notice and this permission notice appear in all copies.
#
# THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
# WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
# MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
# ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
# WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
# ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
# OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

# Tests for the `mixins` module.

from __future__ import annotations

import pytest

from griffe import Alias, Attribute, Class, Module, module_vtree


def test_access_members_using_string_and_tuples() -> None:
    """Assert wa can access the same members with both strings and tuples."""
    module = module_vtree("a.b.c.d")
    assert module["b"] is module[("b",)]
    assert module["b.c"] is module[("b", "c")]
    assert module["b.c.d"] is module[("b", "c", "d")]


@pytest.mark.parametrize("key", ["extra", ("extra",), "Nested.extra", ("Nested", "extra")])
@pytest.mark.parametrize("chained", [False, True])
def test_set_member_through_alias(key: str | tuple[str, ...], chained: bool) -> None:
    """Members added through aliases belong to the final target."""
    module = Module("module")
    target = Class("Target", parent=module)
    target.set_member("Nested", Class("Nested"))
    alias = Alias("Public", target, parent=module)
    if chained:
        alias = Alias("Reexported", alias, parent=module)
    member = Attribute("extra", annotation="int")

    alias.set_member(key, member)

    # Both paths expose the member, but its parent and canonical path remain on the target.
    assert target.get_member(key) is member
    assert alias.get_member(key).final_target is member
    expected_parent = target["Nested"] if "Nested" in key else target
    assert member.parent is expected_parent
    assert member.canonical_path == f"{expected_parent.path}.extra"


def test_replace_member_through_alias() -> None:
    """Replacing a member through an alias updates aliases to that member."""
    module = Module("module")
    target = Class("Target", parent=module)
    target.set_member("extra", Attribute("extra", annotation="int"))
    alias = Alias("Public", target, parent=module)
    member_alias = alias.get_member("extra")
    replacement = Attribute("extra", annotation="str")

    alias.set_member("extra", replacement)

    assert target.get_member("extra") is replacement
    assert member_alias.final_target is replacement
    assert replacement.parent is target
