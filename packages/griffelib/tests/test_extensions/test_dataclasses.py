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

# Test the dataclasses extension.

import pytest

from griffe import ParameterKind, load_extensions, temporary_visited_package


@pytest.mark.parametrize("decorator", ["@dataclass", "@dataclass(slots=True)", "@dataclass(init=False)"])
@pytest.mark.parametrize("custom_init", [False, True])
def test_dataclass_field_labels(decorator: str, custom_init: bool) -> None:
    """Test that dataclass fields are labeled as instance attributes regardless of constructor generation."""
    # Include fields with different defaults and attributes that are not dataclass fields.
    code = f"""
        from dataclasses import dataclass, field
        from typing import ClassVar

        {decorator}
        class Point:
            required: int
            default: int = 0
            factory: list[int] = field(default_factory=list)
            non_init: int = field(default=0, init=False)
            classvar: ClassVar[int]
            classvar_default: ClassVar[int] = 0
            unannotated = 0

            {"def __init__(self): pass" if custom_init else ""}

        class Ordinary:
            default: int = 0
    """

    with temporary_visited_package("pkg", {"__init__.py": code}) as pkg:
        point = pkg["Point"]

    # Only annotated instance fields lose the class-attribute label.
    for name in ("required", "default", "factory", "non_init"):
        assert point[name].labels == {"instance-attribute"}

    for name in ("classvar", "classvar_default"):
        assert point[name].labels == {"class-attribute"}

    assert point["unannotated"].labels == {"class-attribute", "instance-attribute"}
    assert pkg["Ordinary.default"].labels == {"class-attribute", "instance-attribute"}


def test_dataclass_support() -> None:
    """Test our `dataclass` support."""
    code = """
        from dataclasses import dataclass

        @dataclass
        class Point:
            x: int
            '''Docstring for x.'''
            y: int
            '''Docstring for y.'''
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    assert "__init__" in point.members
    init = point["__init__"]
    assert len(init.parameters) == 3
    assert "self" in init.parameters
    assert "x" in init.parameters
    assert "y" in init.parameters
    assert str(init.parameters["x"].annotation) == "int"
    assert str(init.parameters["y"].annotation) == "int"
    assert init.parameters["x"].docstring.value == "Docstring for x."
    assert init.parameters["y"].docstring.value == "Docstring for y."
    assert init.returns == "None"


def test_non_init_fields() -> None:
    """Test that non-init fields are not included in the `__init__` method."""
    code = """
        from dataclasses import dataclass, field

        @dataclass
        class Point:
            x: int
            '''Docstring for x.'''
            y: int = field(init=False)
            '''Docstring for y.'''
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    assert "__init__" in point.members
    init = point["__init__"]
    assert len(init.parameters) == 2
    assert "self" in init.parameters
    assert "x" in init.parameters
    assert "y" not in init.parameters


def test_classvar_fields() -> None:
    """Test that `ClassVar` fields are not included in the `__init__` method."""
    code = """
        from dataclasses import dataclass
        from typing import ClassVar

        @dataclass
        class Point:
            x: int
            '''Docstring for x.'''
            y: ClassVar[int]
            '''Docstring for y.'''
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    assert "__init__" in point.members
    init = point["__init__"]
    assert len(init.parameters) == 2
    assert "self" in init.parameters
    assert "x" in init.parameters
    assert "y" not in init.parameters


def test_kw_only_fields() -> None:
    """Test that `kw_only` fields are included as keyword-only parameters in the `__init__` method."""
    code = """
        from dataclasses import dataclass, field

        @dataclass
        class Point:
            x: int
            '''Docstring for x.'''
            y: int = field(kw_only=True)
            '''Docstring for y.'''
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    assert "__init__" in point.members
    init = point["__init__"]
    assert len(init.parameters) == 3
    assert "self" in init.parameters
    assert "x" in init.parameters
    assert "y" in init.parameters
    assert init.parameters["y"].kind is ParameterKind.keyword_only


def test_kw_only_sentinel() -> None:
    """Test that the `KW_ONLY` sentinel works."""
    code = """
        from dataclasses import dataclass, KW_ONLY

        @dataclass
        class Point:
            x: int
            '''Docstring for x.'''
            _: KW_ONLY
            y: int
            '''Docstring for y.'''
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    assert "__init__" in point.members
    init = point["__init__"]
    assert len(init.parameters) == 3
    assert "self" in init.parameters
    assert "x" in init.parameters
    assert "y" in init.parameters
    assert init.parameters["y"].kind is ParameterKind.keyword_only


def test_all_kw_only_fields() -> None:
    """Test that all fields can be made keyword-only."""
    code = """
        from dataclasses import dataclass

        @dataclass(kw_only=True)
        class Point:
            x: int
            '''Docstring for x.'''
            y: int
            '''Docstring for y.'''
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    assert "__init__" in point.members
    init = point["__init__"]
    assert len(init.parameters) == 3
    assert "self" in init.parameters
    assert "x" in init.parameters
    assert "y" in init.parameters
    assert init.parameters["x"].kind is ParameterKind.keyword_only
    assert init.parameters["y"].kind is ParameterKind.keyword_only


def test_field_kw_only_overrides_class_kw_only() -> None:
    """Test that `field(kw_only=False)` takes precedence over `@dataclass(kw_only=True)`."""
    code = """
        from dataclasses import dataclass, field

        @dataclass(kw_only=True)
        class Point:
            x: int = 0
            y: int = field(default=0, kw_only=False)
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    init = point["__init__"]
    assert [param.name for param in init.parameters] == ["self", "y", "x"]
    assert init.parameters["x"].kind is ParameterKind.keyword_only
    assert init.parameters["y"].kind is ParameterKind.positional_or_keyword


def test_field_kw_only_overrides_kw_only_sentinel() -> None:
    """Test that `field(kw_only=False)` takes precedence over the `KW_ONLY` sentinel."""
    code = """
        from dataclasses import dataclass, field, KW_ONLY

        @dataclass
        class Point:
            x: int
            _: KW_ONLY
            y: int = 0
            z: int = field(default=0, kw_only=False)
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    init = point["__init__"]
    assert [param.name for param in init.parameters] == ["self", "x", "z", "y"]
    assert init.parameters["y"].kind is ParameterKind.keyword_only
    assert init.parameters["z"].kind is ParameterKind.positional_or_keyword


@pytest.mark.parametrize("plain_decorator", ["@dataclass", ""], ids=["dataclass", "not-dataclass"])
def test_fields_merged_from_each_base_in_diamond_inheritance(plain_decorator: str) -> None:
    """Test that each base brings all its fields, inherited ones included, in reversed MRO order like in Python."""
    code = f"""
        from dataclasses import dataclass

        @dataclass
        class Base:
            x: int = 0

        @dataclass
        class Override(Base):
            x: int = 1

        {plain_decorator}
        class Plain(Base):
            pass

        @dataclass
        class Point(Plain, Override):
            pass
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    init = point["__init__"]
    # `Plain` comes after `Override` in reversed MRO order, and brings back `Base.x`.
    assert [param.name for param in init.parameters] == ["self", "x"]
    assert init.parameters["x"].default == "0"


@pytest.mark.parametrize("annotation", ["int", "InitVar[int]"])
def test_fields_inherited_from_dataclass_with_init_disabled(annotation: str) -> None:
    """Test that a dataclass with `init=False` still contributes field overrides to subclasses."""
    # Both parents override Base.x, but Left does not generate its own initializer.
    code = f"""
        from dataclasses import dataclass, InitVar

        @dataclass
        class Base:
            x: int = 0

        @dataclass(init=False)
        class Left(Base):
            x: {annotation} = 1

        @dataclass
        class Right(Base):
            x: int = 1

        @dataclass
        class Point(Left, Right):
            pass
    """

    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
        left = pkg["Left"]

    # Left's override wins over Right's fields, including the inherited Base.x.
    init = point["__init__"]
    assert [param.name for param in init.parameters] == ["self", "x"]
    assert init.parameters["x"].default == "1"
    assert "__init__" not in left.members


def test_inherited_field_redeclared_as_non_init() -> None:
    """Test that a field redeclared with `init=False` in a subclass is removed from the `__init__` method."""
    code = """
        from dataclasses import dataclass, field

        @dataclass
        class Base:
            x: int
            y: int = 0

        @dataclass
        class Point(Base):
            y: int = field(default=1, init=False)
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    init = point["__init__"]
    assert [param.name for param in init.parameters] == ["self", "x"]


def test_non_init_field_stays_hidden_in_subclasses() -> None:
    """Test that a field redeclared with `init=False` stays out of the `__init__` method of further subclasses."""
    code = """
        from dataclasses import dataclass, field

        @dataclass
        class Base:
            x: int
            y: int = 0

        @dataclass
        class Middle(Base):
            y: int = field(default=1, init=False)

        @dataclass
        class Point(Middle):
            z: int = 0
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    init = point["__init__"]
    assert [param.name for param in init.parameters] == ["self", "x", "z"]


def test_redeclared_field_keeps_its_position() -> None:
    """Test that a field redeclared in a subclass keeps the position of its first declaration."""
    code = """
        from dataclasses import dataclass, field

        @dataclass
        class Base:
            x: int = 0
            y: int = 0
            z: int = 0

        @dataclass
        class Middle(Base):
            y: int = field(default=1, init=False)

        @dataclass
        class Point(Middle):
            y: int = 2
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    init = point["__init__"]
    assert [param.name for param in init.parameters] == ["self", "x", "y", "z"]
    assert init.parameters["y"].default == "2"


@pytest.mark.parametrize(
    ("decorator", "default", "expected"),
    [
        ("@dataclass", "1", "1"),
        ("@dataclass", "field(default=1)", "1"),
        ("@dataclass", "field(default_factory=int)", None),
        ("@dataclass(slots=True)", "1", None),
    ],
)
def test_reannotated_field_uses_inherited_class_value(decorator: str, default: str, expected: str | None) -> None:
    """Test that only defaults available as class attributes survive re-annotation."""
    code = f"""
        from dataclasses import dataclass, field

        {decorator}
        class Parent:
            size: float = {default}

        @dataclass
        class Child(Parent):
            size: int
    """

    with temporary_visited_package("pkg", {"__init__.py": code}) as pkg:
        size = pkg["Child"].parameters["size"]

    assert str(size.annotation) == "int"
    assert size.default == expected
    assert size.required is (expected is None)


def test_reannotated_field_follows_class_attribute_lookup() -> None:
    """Test that a factory exposes an earlier default while a slot shadows it."""
    code = """
        from dataclasses import dataclass, field

        @dataclass
        class Base:
            size: int = 1

        @dataclass
        class Factory(Base):
            size: int = field(default_factory=int)

        @dataclass(slots=True)
        class Slotted(Base):
            size: int = 2

        @dataclass
        class FromFactory(Factory):
            size: int

        @dataclass
        class FromSlot(Slotted):
            size: int

        @dataclass
        class Explicit(Base):
            size: int = 3

        @dataclass
        class Required(Base):
            size: int = field()
    """

    with temporary_visited_package("pkg", {"__init__.py": code}) as pkg:
        assert pkg["FromFactory"].parameters["size"].default == "1"
        assert pkg["FromSlot"].parameters["size"].required
        assert pkg["Explicit"].parameters["size"].default == "3"
        assert pkg["Required"].parameters["size"].required


def test_fields_inherited_through_multiple_bases() -> None:
    """Test that each base contributes all its fields, inherited ones included, like in Python."""
    code = """
        from dataclasses import dataclass, field

        @dataclass
        class Base:
            x: int = 0

        @dataclass
        class Hidden(Base):
            x: int = field(default=1, init=False)

        @dataclass
        class Plain(Base):
            pass

        @dataclass
        class Point(Plain, Hidden):
            pass
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    init = point["__init__"]
    # `Plain` comes after `Hidden` in reversed MRO order, and brings back `Base.x`.
    assert [param.name for param in init.parameters] == ["self", "x"]
    assert init.parameters["x"].default == "0"


def test_fields_inherited_through_a_plain_base() -> None:
    """Test that a base that is not a dataclass contributes the fields of the first dataclass in its MRO."""
    code = """
        from dataclasses import dataclass, field

        @dataclass
        class Base:
            x: int = 0

        @dataclass
        class Hidden(Base):
            x: int = field(default=1, init=False)

        class Plain(Base):
            pass

        @dataclass
        class Point(Plain, Hidden):
            pass
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    init = point["__init__"]
    # Like in Python, `Plain` brings back the fields of `Base` after `Hidden` in reversed MRO order.
    assert [param.name for param in init.parameters] == ["self", "x"]
    assert init.parameters["x"].default == "0"


def test_inherited_field_redeclared_as_class_variable() -> None:
    """Test that a field redeclared as a `ClassVar` in a subclass is removed from the `__init__` method."""
    code = """
        from dataclasses import dataclass
        from typing import ClassVar

        @dataclass
        class Base:
            x: int = 0
            y: int = 0

        @dataclass
        class Point(Base):
            y: ClassVar[int] = 1
    """
    with temporary_visited_package(
        "pkg",
        {"__init__.py": code},
        extensions=load_extensions("dataclasses"),
    ) as pkg:
        point = pkg["Point"]
    init = point["__init__"]
    assert [param.name for param in init.parameters] == ["self", "x"]
