# Models

Griffe stores information extracted from Python source code into data models.

These models represent trees of objects, starting with modules, and containing classes, functions, attributes, and type aliases.

Modules can have submodules, classes, functions, attributes, and type aliases. Classes can have nested classes, methods, attributes, and type aliases. Functions and attributes do not have any members.

Indirections to objects declared in other modules are represented as "aliases". An alias therefore represents an imported object, and behaves almost exactly like the object it points to: it is a light wrapper around the object, with special methods and properties that allow to access the target's data transparently.

The 6 models:

- [`Module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/module/index.md#griffe.Module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Module</span>")
- [`Class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Class</span>")
- [`Function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Function</span>")
- [`Attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/attribute/index.md#griffe.Attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Attribute</span>")
- [`Alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Alias</span>")
- [`TypeAlias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/type_alias/index.md#griffe.TypeAlias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">TypeAlias</span>")

## **Model kind enumeration**

## Kind

Bases: `StrEnum`

```

              flowchart TD
              griffe.Kind[Kind]

              

              click griffe.Kind href "" "griffe.Kind"
            
```

Enumeration of the different object kinds.

Attributes:

- **`ALIAS`** –

  Aliases (imported objects).
- **`ATTRIBUTE`** –

  Attributes and properties.
- **`CLASS`** –

  Classes.
- **`FUNCTION`** –

  Functions and methods.
- **`MODULE`** –

  Modules.
- **`TYPE_ALIAS`** –

  Type aliases.

### ALIAS

```
ALIAS = 'alias'
```

Aliases (imported objects).

### ATTRIBUTE

```
ATTRIBUTE = 'attribute'
```

Attributes and properties.

### CLASS

```
CLASS = 'class'
```

Classes.

### FUNCTION

```
FUNCTION = 'function'
```

Functions and methods.

### MODULE

```
MODULE = 'module'
```

Modules.

### TYPE\_ALIAS

```
TYPE_ALIAS = 'type alias'
```

Type aliases.

## **Model base classes**

## GetMembersMixin

Mixin class to share methods for accessing members.

Methods:

- **`__getitem__`** –

  Get a member with its name or path.
- **`get_member`** –

  Get a member with its name or path.

### \_\_getitem\_\_

```
__getitem__(key: str | Sequence[str]) -> Any
```

Get a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Members will be looked up in both declared members and inherited ones, triggering computation of the latter.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> foo = griffe_object["foo"]
>>> bar = griffe_object["path.to.bar"]
>>> qux = griffe_object[("path", "to", "qux")]
```

### get\_member

```
get_member(key: str | Sequence[str]) -> Any
```

Get a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Members will be looked up in declared members only, not inherited ones.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> foo = griffe_object["foo"]
>>> bar = griffe_object["path.to.bar"]
>>> bar = griffe_object[("path", "to", "bar")]
```

## SetMembersMixin

Mixin class to share methods for setting members.

Methods:

- **`__setitem__`** –

  Set a member with its name or path.
- **`set_member`** –

  Set a member with its name or path.

### \_\_setitem\_\_

```
__setitem__(
    key: str | Sequence[str], value: Object | Alias
) -> None
```

Set a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.
- #### **`value`**

  (`Object | Alias`) –

  The member.

Examples:

```
>>> griffe_object["foo"] = foo
>>> griffe_object["path.to.bar"] = bar
>>> griffe_object[("path", "to", "qux")] = qux
```

### set\_member

```
set_member(
    key: str | Sequence[str], value: Object | Alias
) -> None
```

Set a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.
- #### **`value`**

  (`Object | Alias`) –

  The member.

Examples:

```
>>> griffe_object.set_member("foo", foo)
>>> griffe_object.set_member("path.to.bar", bar)
>>> griffe_object.set_member(("path", "to", "qux"), qux)
```

## DelMembersMixin

Mixin class to share methods for deleting members.

Methods:

- **`__delitem__`** –

  Delete a member with its name or path.
- **`del_member`** –

  Delete a member with its name or path.

### \_\_delitem\_\_

```
__delitem__(key: str | Sequence[str]) -> None
```

Delete a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Members will be looked up in both declared members and inherited ones, triggering computation of the latter.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> del griffe_object["foo"]
>>> del griffe_object["path.to.bar"]
>>> del griffe_object[("path", "to", "qux")]
```

### del\_member

```
del_member(key: str | Sequence[str]) -> None
```

Delete a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Members will be looked up in declared members only, not inherited ones.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> griffe_object.del_member("foo")
>>> griffe_object.del_member("path.to.bar")
>>> griffe_object.del_member(("path", "to", "qux"))
```

## SerializationMixin

Mixin class to share methods for de/serializing objects.

Methods:

- **`as_json`** –

  Return this object's data as a JSON string.
- **`from_json`** –

  Create an instance of this class from a JSON string.

### as\_json

```
as_json(*, full: bool = False, **kwargs: Any) -> str
```

Return this object's data as a JSON string.

Parameters:

- #### **`full`**

  (`bool`, default: `False` ) –

  Whether to return full info, or just base info.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional serialization options passed to encoder.

Returns:

- `str` –

  A JSON string.

### from\_json

```
from_json(json_string: str, **kwargs: Any) -> _ObjType
```

Create an instance of this class from a JSON string.

Parameters:

- #### **`json_string`**

  (`str`) –

  JSON to decode into Object.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional options passed to decoder.

Returns:

- `_ObjType` –

  An Object instance.

Raises:

- `TypeError` –

  When the json\_string does not represent and object of the class from which this classmethod has been called.

## ObjectAliasMixin

Bases: `GetMembersMixin`, `SetMembersMixin`, `DelMembersMixin`, `SerializationMixin`

```

              flowchart TD
              griffe.ObjectAliasMixin[ObjectAliasMixin]
              griffe._internal.mixins.GetMembersMixin[GetMembersMixin]
              griffe._internal.mixins.SetMembersMixin[SetMembersMixin]
              griffe._internal.mixins.DelMembersMixin[DelMembersMixin]
              griffe._internal.mixins.SerializationMixin[SerializationMixin]

                              griffe._internal.mixins.GetMembersMixin --> griffe.ObjectAliasMixin
                
                griffe._internal.mixins.SetMembersMixin --> griffe.ObjectAliasMixin
                
                griffe._internal.mixins.DelMembersMixin --> griffe.ObjectAliasMixin
                
                griffe._internal.mixins.SerializationMixin --> griffe.ObjectAliasMixin
                


              click griffe.ObjectAliasMixin href "" "griffe.ObjectAliasMixin"
              click griffe._internal.mixins.GetMembersMixin href "" "griffe._internal.mixins.GetMembersMixin"
              click griffe._internal.mixins.SetMembersMixin href "" "griffe._internal.mixins.SetMembersMixin"
              click griffe._internal.mixins.DelMembersMixin href "" "griffe._internal.mixins.DelMembersMixin"
              click griffe._internal.mixins.SerializationMixin href "" "griffe._internal.mixins.SerializationMixin"
            
```

Mixin class to share methods that appear both in objects and aliases, unchanged.

Methods:

- **`__delitem__`** –

  Delete a member with its name or path.
- **`__getitem__`** –

  Get a member with its name or path.
- **`__setitem__`** –

  Set a member with its name or path.
- **`as_json`** –

  Return this object's data as a JSON string.
- **`del_member`** –

  Delete a member with its name or path.
- **`from_json`** –

  Create an instance of this class from a JSON string.
- **`get_member`** –

  Get a member with its name or path.
- **`set_member`** –

  Set a member with its name or path.

Attributes:

- **`all_members`** (`dict[str, Object | Alias]`) –

  All members (declared and inherited).
- **`attributes`** (`dict[str, Attribute]`) –

  The attribute members.
- **`classes`** (`dict[str, Class]`) –

  The class members.
- **`functions`** (`dict[str, Function]`) –

  The function members.
- **`is_class_private`** (`bool`) –

  Whether this object/alias is class-private (starts with `__` and is a class member).
- **`is_deprecated`** (`bool`) –

  Whether this object is deprecated.
- **`is_exported`** (`bool`) –

  Whether this object/alias is exported (listed in `__all__`).
- **`is_generic`** (`bool`) –

  Whether this object is generic.
- **`is_imported`** (`bool`) –

  Whether this object/alias was imported from another module.
- **`is_private`** (`bool`) –

  Whether this object/alias is private (starts with `_`) but not special.
- **`is_public`** (`bool`) –

  Whether this object is considered public.
- **`is_special`** (`bool`) –

  Whether this object/alias is special ("dunder" attribute/method, starts and end with `__`).
- **`is_wildcard_exposed`** (`bool`) –

  Whether this object/alias is exposed to wildcard imports.
- **`modules`** (`dict[str, Module]`) –

  The module members.
- **`type_aliases`** (`dict[str, TypeAlias]`) –

  The type alias members.

### all\_members

```
all_members: dict[str, Object | Alias]
```

All members (declared and inherited).

This method is part of the consumer API: do not use when producing Griffe trees!

### attributes

```
attributes: dict[str, Attribute]
```

The attribute members.

This method is part of the consumer API: do not use when producing Griffe trees!

### classes

```
classes: dict[str, Class]
```

The class members.

This method is part of the consumer API: do not use when producing Griffe trees!

### functions

```
functions: dict[str, Function]
```

The function members.

This method is part of the consumer API: do not use when producing Griffe trees!

### is\_class\_private

```
is_class_private: bool
```

Whether this object/alias is class-private (starts with `__` and is a class member).

### is\_deprecated

```
is_deprecated: bool
```

Whether this object is deprecated.

### is\_exported

```
is_exported: bool
```

Whether this object/alias is exported (listed in `__all__`).

### is\_generic

```
is_generic: bool
```

Whether this object is generic.

### is\_imported

```
is_imported: bool
```

Whether this object/alias was imported from another module.

### is\_private

```
is_private: bool
```

Whether this object/alias is private (starts with `_`) but not special.

### is\_public

```
is_public: bool
```

Whether this object is considered public.

In modules, developers can mark objects as public thanks to the `__all__` variable. In classes however, there is no convention or standard to do so.

Therefore, to decide whether an object is public, we follow this algorithm:

- If the object's `public` attribute is set (boolean), return its value.
- If the object is listed in its parent's (a module) `__all__` attribute, it is public.
- If the parent (module) defines `__all__` and the object is not listed in, it is private.
- If the object has a private name, it is private.
- If the object was imported from another module, it is private.
- Otherwise, the object is public.

### is\_special

```
is_special: bool
```

Whether this object/alias is special ("dunder" attribute/method, starts and end with `__`).

### is\_wildcard\_exposed

```
is_wildcard_exposed: bool
```

Whether this object/alias is exposed to wildcard imports.

To be exposed to wildcard imports, an object/alias must:

- be available at runtime
- have a module as parent
- be listed in `__all__` if `__all__` is defined
- or not be private (having a name starting with an underscore)

Special case for Griffe trees: a submodule is only exposed if its parent imports it.

Returns:

- `bool` –

  True or False.

### modules

```
modules: dict[str, Module]
```

The module members.

This method is part of the consumer API: do not use when producing Griffe trees!

### type\_aliases

```
type_aliases: dict[str, TypeAlias]
```

The type alias members.

This method is part of the consumer API: do not use when producing Griffe trees!

### \_\_delitem\_\_

```
__delitem__(key: str | Sequence[str]) -> None
```

Delete a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Members will be looked up in both declared members and inherited ones, triggering computation of the latter.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> del griffe_object["foo"]
>>> del griffe_object["path.to.bar"]
>>> del griffe_object[("path", "to", "qux")]
```

### \_\_getitem\_\_

```
__getitem__(key: str | Sequence[str]) -> Any
```

Get a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Members will be looked up in both declared members and inherited ones, triggering computation of the latter.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> foo = griffe_object["foo"]
>>> bar = griffe_object["path.to.bar"]
>>> qux = griffe_object[("path", "to", "qux")]
```

### \_\_setitem\_\_

```
__setitem__(
    key: str | Sequence[str], value: Object | Alias
) -> None
```

Set a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.
- #### **`value`**

  (`Object | Alias`) –

  The member.

Examples:

```
>>> griffe_object["foo"] = foo
>>> griffe_object["path.to.bar"] = bar
>>> griffe_object[("path", "to", "qux")] = qux
```

### as\_json

```
as_json(*, full: bool = False, **kwargs: Any) -> str
```

Return this object's data as a JSON string.

Parameters:

- #### **`full`**

  (`bool`, default: `False` ) –

  Whether to return full info, or just base info.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional serialization options passed to encoder.

Returns:

- `str` –

  A JSON string.

### del\_member

```
del_member(key: str | Sequence[str]) -> None
```

Delete a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Members will be looked up in declared members only, not inherited ones.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> griffe_object.del_member("foo")
>>> griffe_object.del_member("path.to.bar")
>>> griffe_object.del_member(("path", "to", "qux"))
```

### from\_json

```
from_json(json_string: str, **kwargs: Any) -> _ObjType
```

Create an instance of this class from a JSON string.

Parameters:

- #### **`json_string`**

  (`str`) –

  JSON to decode into Object.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional options passed to decoder.

Returns:

- `_ObjType` –

  An Object instance.

Raises:

- `TypeError` –

  When the json\_string does not represent and object of the class from which this classmethod has been called.

### get\_member

```
get_member(key: str | Sequence[str]) -> Any
```

Get a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Members will be looked up in declared members only, not inherited ones.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> foo = griffe_object["foo"]
>>> bar = griffe_object["path.to.bar"]
>>> bar = griffe_object[("path", "to", "bar")]
```

### set\_member

```
set_member(
    key: str | Sequence[str], value: Object | Alias
) -> None
```

Set a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.
- #### **`value`**

  (`Object | Alias`) –

  The member.

Examples:

```
>>> griffe_object.set_member("foo", foo)
>>> griffe_object.set_member("path.to.bar", bar)
>>> griffe_object.set_member(("path", "to", "qux"), qux)
```

## Object

```
Object(
    name: str,
    *,
    lineno: int | None = None,
    endlineno: int | None = None,
    runtime: bool = True,
    docstring: Docstring | None = None,
    type_parameters: TypeParameters | None = None,
    parent: Module | Class | None = None,
    lines_collection: LinesCollection | None = None,
    modules_collection: ModulesCollection | None = None,
    git_info: GitInfo | None = None,
    analysis: Literal["static", "dynamic"] | None = None,
)
```

Bases: `ObjectAliasMixin`

```

              flowchart TD
              griffe.Object[Object]
              griffe._internal.mixins.ObjectAliasMixin[ObjectAliasMixin]
              griffe._internal.mixins.GetMembersMixin[GetMembersMixin]
              griffe._internal.mixins.SetMembersMixin[SetMembersMixin]
              griffe._internal.mixins.DelMembersMixin[DelMembersMixin]
              griffe._internal.mixins.SerializationMixin[SerializationMixin]

                              griffe._internal.mixins.ObjectAliasMixin --> griffe.Object
                                griffe._internal.mixins.GetMembersMixin --> griffe._internal.mixins.ObjectAliasMixin
                
                griffe._internal.mixins.SetMembersMixin --> griffe._internal.mixins.ObjectAliasMixin
                
                griffe._internal.mixins.DelMembersMixin --> griffe._internal.mixins.ObjectAliasMixin
                
                griffe._internal.mixins.SerializationMixin --> griffe._internal.mixins.ObjectAliasMixin
                



              click griffe.Object href "" "griffe.Object"
              click griffe._internal.mixins.ObjectAliasMixin href "" "griffe._internal.mixins.ObjectAliasMixin"
              click griffe._internal.mixins.GetMembersMixin href "" "griffe._internal.mixins.GetMembersMixin"
              click griffe._internal.mixins.SetMembersMixin href "" "griffe._internal.mixins.SetMembersMixin"
              click griffe._internal.mixins.DelMembersMixin href "" "griffe._internal.mixins.DelMembersMixin"
              click griffe._internal.mixins.SerializationMixin href "" "griffe._internal.mixins.SerializationMixin"
            
```

An abstract class representing a Python object.

Parameters:

- ### **`name`**

  (`str`) –

  The object name, as declared in the code.
- ### **`lineno`**

  (`int | None`, default: `None` ) –

  The object starting line, or None for modules. Lines start at 1.
- ### **`endlineno`**

  (`int | None`, default: `None` ) –

  The object ending line (inclusive), or None for modules.
- ### **`runtime`**

  (`bool`, default: `True` ) –

  Whether this object is present at runtime or not.
- ### **`docstring`**

  (`Docstring | None`, default: `None` ) –

  The object docstring.
- ### **`type_parameters`**

  (`TypeParameters | None`, default: `None` ) –

  The object type parameters, if any.
- ### **`parent`**

  (`Module | Class | None`, default: `None` ) –

  The object parent.
- ### **`lines_collection`**

  (`LinesCollection | None`, default: `None` ) –

  A collection of source code lines.
- ### **`modules_collection`**

  (`ModulesCollection | None`, default: `None` ) –

  A collection of modules.
- ### **`git_info`**

  (`GitInfo | None`, default: `None` ) –

  Git information.
- ### **`analysis`**

  (`Literal['static', 'dynamic'] | None`, default: `None` ) –

  The type of analysis used to load this object. None means the object was created manually.

Methods:

- **`__bool__`** –

  An object is always true-ish.
- **`__delitem__`** –

  Delete a member with its name or path.
- **`__getitem__`** –

  Get a member with its name or path.
- **`__len__`** –

  The number of members in this object, recursively.
- **`__setitem__`** –

  Set a member with its name or path.
- **`as_dict`** –

  Return this object's data as a dictionary.
- **`as_json`** –

  Return this object's data as a JSON string.
- **`del_member`** –

  Delete a member with its name or path.
- **`filter_members`** –

  Filter and return members based on predicates.
- **`from_json`** –

  Create an instance of this class from a JSON string.
- **`get_member`** –

  Get a member with its name or path.
- **`has_labels`** –

  Tell if this object has all the given labels.
- **`is_kind`** –

  Tell if this object is of the given kind.
- **`resolve`** –

  Resolve a name within this object's and parents' scope.
- **`set_member`** –

  Set a member with its name or path.

Attributes:

- **`aliases`** (`dict[str, Alias]`) –

  The aliases pointing to this object.
- **`all_members`** (`dict[str, Object | Alias]`) –

  All members (declared and inherited).
- **`analysis`** (`Literal['static', 'dynamic'] | None`) –

  The type of analysis used to load this object.
- **`attributes`** (`dict[str, Attribute]`) –

  The attribute members.
- **`canonical_path`** (`str`) –

  The full dotted path of this object.
- **`classes`** (`dict[str, Class]`) –

  The class members.
- **`deprecated`** (`bool | str | None`) –

  Whether this object is deprecated (boolean or deprecation message).
- **`docstring`** (`Docstring | None`) –

  The object docstring.
- **`endlineno`** (`int | None`) –

  The ending line number of the object.
- **`exports`** (`list[str | ExprName] | None`) –

  The names of the objects exported by this (module) object through the `__all__` variable.
- **`extra`** (`dict[str, dict[str, Any]]`) –

  Namespaced dictionaries storing extra metadata for this object, used by extensions.
- **`filepath`** (`Path | list[Path]`) –

  The file path (or directory list for namespace packages) where this object was defined.
- **`functions`** (`dict[str, Function]`) –

  The function members.
- **`git_info`** (`GitInfo | None`) –

  Git information for this object, if available.
- **`has_docstring`** (`bool`) –

  Whether this object has a docstring (empty or not).
- **`has_docstrings`** (`bool`) –

  Whether this object or any of its members has a docstring (empty or not).
- **`imports`** (`dict[str, str]`) –

  The other objects imported by this object.
- **`inherited`** (`bool`) –

  Always false for objects.
- **`inherited_members`** (`dict[str, Alias]`) –

  Members that are inherited from base classes.
- **`is_alias`** (`bool`) –

  Always false for objects.
- **`is_attribute`** (`bool`) –

  Whether this object is an attribute.
- **`is_class`** (`bool`) –

  Whether this object is a class.
- **`is_class_private`** (`bool`) –

  Whether this object/alias is class-private (starts with `__` and is a class member).
- **`is_collection`** (`bool`) –

  Always false for objects.
- **`is_deprecated`** (`bool`) –

  Whether this object is deprecated.
- **`is_exported`** (`bool`) –

  Whether this object/alias is exported (listed in `__all__`).
- **`is_function`** (`bool`) –

  Whether this object is a function.
- **`is_generic`** (`bool`) –

  Whether this object is generic.
- **`is_imported`** (`bool`) –

  Whether this object/alias was imported from another module.
- **`is_init_method`** (`bool`) –

  Whether this function is an `__init__` method.
- **`is_init_module`** (`bool`) –

  Whether this object is an `__init__.py` module.
- **`is_module`** (`bool`) –

  Whether this object is a module.
- **`is_namespace_package`** (`bool`) –

  Whether this object is a namespace package (top folder, no `__init__.py`).
- **`is_namespace_subpackage`** (`bool`) –

  Whether this object is a namespace subpackage.
- **`is_package`** (`bool`) –

  Whether this object is a package (top module).
- **`is_private`** (`bool`) –

  Whether this object/alias is private (starts with `_`) but not special.
- **`is_public`** (`bool`) –

  Whether this object is considered public.
- **`is_special`** (`bool`) –

  Whether this object/alias is special ("dunder" attribute/method, starts and end with `__`).
- **`is_subpackage`** (`bool`) –

  Whether this object is a subpackage.
- **`is_type_alias`** (`bool`) –

  Whether this object is a type alias.
- **`is_wildcard_exposed`** (`bool`) –

  Whether this object/alias is exposed to wildcard imports.
- **`kind`** (`Kind`) –

  The object kind.
- **`labels`** (`set[str]`) –

  The object labels (`property`, `dataclass`, etc.).
- **`lineno`** (`int | None`) –

  The starting line number of the object.
- **`lines`** (`list[str]`) –

  The lines containing the source of this object.
- **`lines_collection`** (`LinesCollection`) –

  The lines collection attached to this object or its parents.
- **`members`** (`dict[str, Object | Alias]`) –

  The object members (modules, classes, functions, attributes, type aliases).
- **`module`** (`Module`) –

  The parent module of this object.
- **`modules`** (`dict[str, Module]`) –

  The module members.
- **`modules_collection`** (`ModulesCollection`) –

  The modules collection attached to this object or its parents.
- **`name`** (`str`) –

  The object name.
- **`package`** (`Module`) –

  The absolute top module (the package) of this object.
- **`parent`** (`Module | Class | None`) –

  The parent of the object (none if top module).
- **`path`** (`str`) –

  The dotted path of this object.
- **`public`** (`bool | None`) –

  Whether this object is public.
- **`relative_filepath`** (`Path`) –

  The file path where this object was defined, relative to the current working directory.
- **`relative_package_filepath`** (`Path`) –

  The file path where this object was defined, relative to the top module path.
- **`runtime`** (`bool`) –

  Whether this object is available at runtime.
- **`source`** (`str`) –

  The source code of this object.
- **`source_link`** (`str | None`) –

  Source link for this object, if available.
- **`type_aliases`** (`dict[str, TypeAlias]`) –

  The type alias members.
- **`type_parameters`** (`TypeParameters`) –

  The object type parameters.

### aliases

```
aliases: dict[str, Alias] = {}
```

The aliases pointing to this object.

### all\_members

```
all_members: dict[str, Object | Alias]
```

All members (declared and inherited).

This method is part of the consumer API: do not use when producing Griffe trees!

### analysis

```
analysis: Literal['static', 'dynamic'] | None = analysis
```

The type of analysis used to load this object.

None means the object was created manually.

### attributes

```
attributes: dict[str, Attribute]
```

The attribute members.

This method is part of the consumer API: do not use when producing Griffe trees!

### canonical\_path

```
canonical_path: str
```

The full dotted path of this object.

The canonical path is the path where the object was defined (not imported).

See also: [`path`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.path> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">path</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### classes

```
classes: dict[str, Class]
```

The class members.

This method is part of the consumer API: do not use when producing Griffe trees!

### deprecated

```
deprecated: bool | str | None = None
```

Whether this object is deprecated (boolean or deprecation message).

### docstring

```
docstring: Docstring | None = docstring
```

The object docstring.

See also: [`has_docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`has_docstrings`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_docstrings> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstrings</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### endlineno

```
endlineno: int | None = endlineno
```

The ending line number of the object.

See also: [`lineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

### exports

```
exports: list[str | ExprName] | None = None
```

The names of the objects exported by this (module) object through the `__all__` variable.

Exports can contain string (object names) or resolvable names, like other lists of exports coming from submodules:

```
from .submodule import __all__ as submodule_all

__all__ = ["hello", *submodule_all]
```

Exports get expanded by the loader before it expands wildcards and resolves aliases.

See also: [`GriffeLoader.expand_exports`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/loaders/index.md#griffe.GriffeLoader.expand_exports> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">expand_exports</span>").

### extra

```
extra: dict[str, dict[str, Any]] = defaultdict(dict)
```

Namespaced dictionaries storing extra metadata for this object, used by extensions.

### filepath

```
filepath: Path | list[Path]
```

The file path (or directory list for namespace packages) where this object was defined.

See also: [`relative_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.relative_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`relative_package_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.relative_package_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_package_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Examples:

```
>>> import griffe
>>> markdown = griffe.load("markdown")
>>> markdown.filepath
PosixPath('~/project/.venv/lib/python3.11/site-packages/markdown/__init__.py')
```

### functions

```
functions: dict[str, Function]
```

The function members.

This method is part of the consumer API: do not use when producing Griffe trees!

### git\_info

```
git_info: GitInfo | None
```

Git information for this object, if available.

### has\_docstring

```
has_docstring: bool
```

Whether this object has a docstring (empty or not).

See also: [`docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`has_docstrings`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_docstrings> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstrings</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### has\_docstrings

```
has_docstrings: bool
```

Whether this object or any of its members has a docstring (empty or not).

Inherited members are not considered. Imported members are not considered, unless they are also public.

See also: [`docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`has_docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### imports

```
imports: dict[str, str] = {}
```

The other objects imported by this object.

Keys are the names within the object (`from ... import ... as AS_NAME`), while the values are the actual names of the objects (`from ... import REAL_NAME as ...`).

### inherited

```
inherited: bool = False
```

Always false for objects.

Only aliases can be marked as inherited.

### inherited\_members

```
inherited_members: dict[str, Alias]
```

Members that are inherited from base classes.

This method is part of the consumer API: do not use when producing Griffe trees!

See also: [`members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

### is\_alias

```
is_alias: bool = False
```

Always false for objects.

### is\_attribute

```
is_attribute: bool
```

Whether this object is an attribute.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

### is\_class

```
is_class: bool
```

Whether this object is a class.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

### is\_class\_private

```
is_class_private: bool
```

Whether this object/alias is class-private (starts with `__` and is a class member).

### is\_collection

```
is_collection: bool = False
```

Always false for objects.

### is\_deprecated

```
is_deprecated: bool
```

Whether this object is deprecated.

### is\_exported

```
is_exported: bool
```

Whether this object/alias is exported (listed in `__all__`).

### is\_function

```
is_function: bool
```

Whether this object is a function.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

### is\_generic

```
is_generic: bool
```

Whether this object is generic.

### is\_imported

```
is_imported: bool
```

Whether this object/alias was imported from another module.

### is\_init\_method

```
is_init_method: bool
```

Whether this function is an `__init__` method.

### is\_init\_module

```
is_init_module: bool
```

Whether this object is an `__init__.py` module.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### is\_module

```
is_module: bool
```

Whether this object is a module.

See also: [`is_init_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_init_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_init_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

### is\_namespace\_package

```
is_namespace_package: bool
```

Whether this object is a namespace package (top folder, no `__init__.py`).

See also: [`is_namespace_subpackage`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_namespace_subpackage> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_namespace_subpackage</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### is\_namespace\_subpackage

```
is_namespace_subpackage: bool
```

Whether this object is a namespace subpackage.

See also: [`is_namespace_package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_namespace_package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_namespace_package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### is\_package

```
is_package: bool
```

Whether this object is a package (top module).

See also: [`is_subpackage`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_subpackage> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_subpackage</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### is\_private

```
is_private: bool
```

Whether this object/alias is private (starts with `_`) but not special.

### is\_public

```
is_public: bool
```

Whether this object is considered public.

In modules, developers can mark objects as public thanks to the `__all__` variable. In classes however, there is no convention or standard to do so.

Therefore, to decide whether an object is public, we follow this algorithm:

- If the object's `public` attribute is set (boolean), return its value.
- If the object is listed in its parent's (a module) `__all__` attribute, it is public.
- If the parent (module) defines `__all__` and the object is not listed in, it is private.
- If the object has a private name, it is private.
- If the object was imported from another module, it is private.
- Otherwise, the object is public.

### is\_special

```
is_special: bool
```

Whether this object/alias is special ("dunder" attribute/method, starts and end with `__`).

### is\_subpackage

```
is_subpackage: bool
```

Whether this object is a subpackage.

See also: [`is_package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### is\_type\_alias

```
is_type_alias: bool
```

Whether this object is a type alias.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

### is\_wildcard\_exposed

```
is_wildcard_exposed: bool
```

Whether this object/alias is exposed to wildcard imports.

To be exposed to wildcard imports, an object/alias must:

- be available at runtime
- have a module as parent
- be listed in `__all__` if `__all__` is defined
- or not be private (having a name starting with an underscore)

Special case for Griffe trees: a submodule is only exposed if its parent imports it.

Returns:

- `bool` –

  True or False.

### kind

```
kind: Kind
```

The object kind.

### labels

```
labels: set[str] = set()
```

The object labels (`property`, `dataclass`, etc.).

See also: [`has_labels`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_labels> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">has_labels</span>").

### lineno

```
lineno: int | None = lineno
```

The starting line number of the object.

See also: [`endlineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.endlineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">endlineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

### lines

```
lines: list[str]
```

The lines containing the source of this object.

See also: [`lines_collection`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lines_collection> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines_collection</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`source`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.source> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">source</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### lines\_collection

```
lines_collection: LinesCollection
```

The lines collection attached to this object or its parents.

See also: [`lines`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lines> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`source`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.source> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">source</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Raises:

- `ValueError` –

  When no modules collection can be found in the object or its parents.

### members

```
members: dict[str, Object | Alias] = {}
```

The object members (modules, classes, functions, attributes, type aliases).

See also: [`inherited_members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.inherited_members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">inherited_members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`get_member`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.get_member> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">get_member</span>"), [`set_member`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.set_member> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">set_member</span>"), [`filter_members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.filter_members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">filter_members</span>").

### module

```
module: Module
```

The parent module of this object.

See also: [`package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Examples:

```
>>> import griffe
>>> markdown = griffe.load("markdown")
>>> markdown["core.Markdown.references"].module
Module(PosixPath('~/project/.venv/lib/python3.11/site-packages/markdown/core.py'))
>>> # The `module` of a module is itself.
>>> markdown["core"].module
Module(PosixPath('~/project/.venv/lib/python3.11/site-packages/markdown/core.py'))
```

Raises:

- `ValueError` –

  When the object is not a module and does not have a parent.

### modules

```
modules: dict[str, Module]
```

The module members.

This method is part of the consumer API: do not use when producing Griffe trees!

### modules\_collection

```
modules_collection: ModulesCollection
```

The modules collection attached to this object or its parents.

Raises:

- `ValueError` –

  When no modules collection can be found in the object or its parents.

### name

```
name: str = name
```

The object name.

### package

```
package: Module
```

The absolute top module (the package) of this object.

See also: [`module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Examples:

```
>>> import griffe
>>> markdown = griffe.load("markdown")
>>> markdown["core.Markdown.references"].package
Module(PosixPath('~/project/.venv/lib/python3.11/site-packages/markdown/__init__.py'))
```

### parent

```
parent: Module | Class | None = parent
```

The parent of the object (none if top module).

### path

```
path: str
```

The dotted path of this object.

On regular objects (not aliases), the path is the canonical path.

See also: [`canonical_path`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.canonical_path> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">canonical_path</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Examples:

```
>>> import griffe
>>> markdown = griffe.load("markdown")
>>> markdown["core.Markdown.references"].path
'markdown.core.Markdown.references'
```

### public

```
public: bool | None = None
```

Whether this object is public.

### relative\_filepath

```
relative_filepath: Path
```

The file path where this object was defined, relative to the current working directory.

If this object's file path is not relative to the current working directory, return its absolute path.

See also: [`filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`relative_package_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.relative_package_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_package_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Raises:

- `ValueError` –

  When the relative path could not be computed.

### relative\_package\_filepath

```
relative_package_filepath: Path
```

The file path where this object was defined, relative to the top module path.

See also: [`filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`relative_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.relative_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Raises:

- `ValueError` –

  When the relative path could not be computed.

### runtime

```
runtime: bool = runtime
```

Whether this object is available at runtime.

Typically, type-guarded objects (under an `if TYPE_CHECKING` condition) are not available at runtime.

### source

```
source: str
```

The source code of this object.

See also: [`lines`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lines> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`lines_collection`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lines_collection> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines_collection</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

### source\_link

```
source_link: str | None
```

Source link for this object, if available.

### type\_aliases

```
type_aliases: dict[str, TypeAlias]
```

The type alias members.

This method is part of the consumer API: do not use when producing Griffe trees!

### type\_parameters

```
type_parameters: TypeParameters = (
    type_parameters or TypeParameters()
)
```

The object type parameters.

### \_\_bool\_\_

```
__bool__() -> bool
```

An object is always true-ish.

### \_\_delitem\_\_

```
__delitem__(key: str | Sequence[str]) -> None
```

Delete a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Members will be looked up in both declared members and inherited ones, triggering computation of the latter.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> del griffe_object["foo"]
>>> del griffe_object["path.to.bar"]
>>> del griffe_object[("path", "to", "qux")]
```

### \_\_getitem\_\_

```
__getitem__(key: str | Sequence[str]) -> Any
```

Get a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Members will be looked up in both declared members and inherited ones, triggering computation of the latter.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> foo = griffe_object["foo"]
>>> bar = griffe_object["path.to.bar"]
>>> qux = griffe_object[("path", "to", "qux")]
```

### \_\_len\_\_

```
__len__() -> int
```

The number of members in this object, recursively.

### \_\_setitem\_\_

```
__setitem__(
    key: str | Sequence[str], value: Object | Alias
) -> None
```

Set a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.
- #### **`value`**

  (`Object | Alias`) –

  The member.

Examples:

```
>>> griffe_object["foo"] = foo
>>> griffe_object["path.to.bar"] = bar
>>> griffe_object[("path", "to", "qux")] = qux
```

### as\_dict

```
as_dict(
    *, full: bool = False, **kwargs: Any
) -> dict[str, Any]
```

Return this object's data as a dictionary.

See also: [`as_json`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.as_json> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">as_json</span>").

Parameters:

- #### **`full`**

  (`bool`, default: `False` ) –

  Whether to return full info, or just base info.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional serialization options.

Returns:

- `dict[str, Any]` –

  A dictionary.

### as\_json

```
as_json(*, full: bool = False, **kwargs: Any) -> str
```

Return this object's data as a JSON string.

Parameters:

- #### **`full`**

  (`bool`, default: `False` ) –

  Whether to return full info, or just base info.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional serialization options passed to encoder.

Returns:

- `str` –

  A JSON string.

### del\_member

```
del_member(key: str | Sequence[str]) -> None
```

Delete a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Members will be looked up in declared members only, not inherited ones.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> griffe_object.del_member("foo")
>>> griffe_object.del_member("path.to.bar")
>>> griffe_object.del_member(("path", "to", "qux"))
```

### filter\_members

```
filter_members(
    *predicates: Callable[[Object | Alias], bool],
) -> dict[str, Object | Alias]
```

Filter and return members based on predicates.

See also: [`members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

Parameters:

- #### **`*predicates`**

  (`Callable[[Object | Alias], bool]`, default: `()` ) –

  A list of predicates, i.e. callables accepting a member as argument and returning a boolean.

Returns:

- `dict[str, Object | Alias]` –

  A dictionary of members.

### from\_json

```
from_json(json_string: str, **kwargs: Any) -> _ObjType
```

Create an instance of this class from a JSON string.

Parameters:

- #### **`json_string`**

  (`str`) –

  JSON to decode into Object.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional options passed to decoder.

Returns:

- `_ObjType` –

  An Object instance.

Raises:

- `TypeError` –

  When the json\_string does not represent and object of the class from which this classmethod has been called.

### get\_member

```
get_member(key: str | Sequence[str]) -> Any
```

Get a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Members will be looked up in declared members only, not inherited ones.

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> foo = griffe_object["foo"]
>>> bar = griffe_object["path.to.bar"]
>>> bar = griffe_object[("path", "to", "bar")]
```

### has\_labels

```
has_labels(*labels: str) -> bool
```

Tell if this object has all the given labels.

See also: [`labels`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.labels> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">labels</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

Parameters:

- #### **`*labels`**

  (`str`, default: `()` ) –

  Labels that must be present.

Returns:

- `bool` –

  True or False.

### is\_kind

```
is_kind(kind: str | Kind | set[str | Kind]) -> bool
```

Tell if this object is of the given kind.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

Parameters:

- #### **`kind`**

  (`str | Kind | set[str | Kind]`) –

  An instance or set of kinds (strings or enumerations).

Raises:

- `ValueError` –

  When an empty set is given as argument.

Returns:

- `bool` –

  True or False.

### resolve

```
resolve(name: str) -> str
```

Resolve a name within this object's and parents' scope.

Parameters:

- #### **`name`**

  (`str`) –

  The name to resolve.

Raises:

- `NameResolutionError` –

  When the name could not be resolved.

Returns:

- `str` –

  The resolved name.

### set\_member

```
set_member(
    key: str | Sequence[str], value: Object | Alias
) -> None
```

Set a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Parameters:

- #### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.
- #### **`value`**

  (`Object | Alias`) –

  The member.

Examples:

```
>>> griffe_object.set_member("foo", foo)
>>> griffe_object.set_member("path.to.bar", bar)
>>> griffe_object.set_member(("path", "to", "qux"), qux)
```

## **Type parameters**

## TypeParameters

```
TypeParameters(*type_parameters: TypeParameter)
```

This class is a container for type parameters.

It allows to get type parameters using their position (index) or their name:

```
>>> type_parameters = TypeParameters(TypeParameter("hello"), kind=TypeParameterKind.type_var)
>>> type_parameters[0] is type_parameters["hello"]
True
```

Parameters:

- ### **`*type_parameters`**

  (`TypeParameter`, default: `()` ) –

  The initial type parameters to add to the container.

Methods:

- **`__contains__`** –

  Whether a type parameter with the given name is present.
- **`__delitem__`** –

  Delete a type parameter by index or name.
- **`__getitem__`** –

  Get a type parameter by index or name.
- **`__iter__`** –

  Iterate over the type parameters, in order.
- **`__len__`** –

  The number of type parameters.
- **`__setitem__`** –

  Set a type parameter by index or name.
- **`add`** –

  Add a type parameter to the container.

### \_\_contains\_\_

```
__contains__(type_param_name: str)
```

Whether a type parameter with the given name is present.

### \_\_delitem\_\_

```
__delitem__(name_or_index: int | str) -> None
```

Delete a type parameter by index or name.

### \_\_getitem\_\_

```
__getitem__(name_or_index: int | str) -> TypeParameter
```

Get a type parameter by index or name.

### \_\_iter\_\_

```
__iter__()
```

Iterate over the type parameters, in order.

### \_\_len\_\_

```
__len__()
```

The number of type parameters.

### \_\_setitem\_\_

```
__setitem__(
    name_or_index: int | str, type_parameter: TypeParameter
) -> None
```

Set a type parameter by index or name.

### add

```
add(type_parameter: TypeParameter) -> None
```

Add a type parameter to the container.

Parameters:

- #### **`type_parameter`**

  (`TypeParameter`) –

  The function parameter to add.

Raises:

- `ValueError` –

  When a type parameter with the same name is already present.

## TypeParameter

```
TypeParameter(
    name: str,
    *,
    kind: TypeParameterKind,
    bound: str | Expr | None = None,
    constraints: Sequence[str | Expr] | None = None,
    default: str | Expr | None = None,
)
```

This class represents a type parameter.

Parameters:

- ### **`name`**

  (`str`) –

  The type parameter name, without leading stars (`*` or `**`).
- ### **`kind`**

  (`TypeParameterKind`) –

  The type parameter kind.
- ### **`bound`**

  (`str | Expr | None`, default: `None` ) –

  The type parameter bound, if any. Mutually exclusive with `constraints`.
- ### **`constraints`**

  (`Sequence[str | Expr] | None`, default: `None` ) –

  The type parameter constraints, if any. Mutually exclusive with `bound`.
- ### **`default`**

  (`str | Expr | None`, default: `None` ) –

  The type parameter default, if any.

Raises:

- `ValueError` –

  When more than one of `bound` and `constraints` is set.

Methods:

- **`as_dict`** –

  Return this type parameter's data as a dictionary.

Attributes:

- **`annotation`** (`str | Expr | None`) –

  The type parameter bound or constraints.
- **`bound`** (`str | Expr | None`) –

  The type parameter bound.
- **`constraints`** (`tuple[str | Expr, ...] | None`) –

  The type parameter constraints.
- **`default`** (`str | Expr | None`) –

  The type parameter default value.
- **`kind`** (`TypeParameterKind`) –

  The type parameter kind.
- **`name`** (`str`) –

  The type parameter name.

### annotation

```
annotation: str | Expr | None
```

The type parameter bound or constraints.

### bound

```
bound: str | Expr | None
```

The type parameter bound.

### constraints

```
constraints: tuple[str | Expr, ...] | None
```

The type parameter constraints.

### default

```
default: str | Expr | None = default
```

The type parameter default value.

### kind

```
kind: TypeParameterKind = kind
```

The type parameter kind.

### name

```
name: str = name
```

The type parameter name.

### as\_dict

```
as_dict(**kwargs: Any) -> dict[str, Any]
```

Return this type parameter's data as a dictionary.

Parameters:

- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional serialization options.

Returns:

- `dict[str, Any]` –

  A dictionary.

## TypeParameterKind

Bases: `StrEnum`

```

              flowchart TD
              griffe.TypeParameterKind[TypeParameterKind]

              

              click griffe.TypeParameterKind href "" "griffe.TypeParameterKind"
            
```

Enumeration of the different type parameter kinds.

Attributes:

- **`param_spec`** –

  Parameter specification variable.
- **`type_var`** –

  Type variable.
- **`type_var_tuple`** –

  Type variable tuple.

### param\_spec

```
param_spec = 'param-spec'
```

Parameter specification variable.

### type\_var

```
type_var = 'type-var'
```

Type variable.

### type\_var\_tuple

```
type_var_tuple = 'type-var-tuple'
```

Type variable tuple.

## **Git information**

## KnownGitService

```
KnownGitService = Literal[
    "github",
    "gitlab",
    "sourcehut",
    "gitea",
    "gogs",
    "forgejo",
    "codeberg",
    "radicle",
]
```

Known Git hosting services.

## GitInfo

```
GitInfo(
    repository: Path,
    service: KnownGitService,
    remote_url: str,
    commit_hash: str,
)
```

Information about a Git repository.

Methods:

- **`from_package`** –

  Create a GitInfo instance from a Griffe package.
- **`get_source_link`** –

  Get the source link for the file at the given line numbers.

Attributes:

- **`commit_hash`** (`str`) –

  A commit hash (usually the current checked-out one).
- **`remote_url`** (`str`) –

  The remote URL of the Git repository.
- **`repository`** (`Path`) –

  The path to the Git repository.
- **`service`** (`KnownGitService`) –

  The Git hosting service (used to build the right URLs).

### commit\_hash

```
commit_hash: str
```

A commit hash (usually the current checked-out one).

### remote\_url

```
remote_url: str
```

The remote URL of the Git repository.

### repository

```
repository: Path
```

The path to the Git repository.

### service

```
service: KnownGitService
```

The Git hosting service (used to build the right URLs).

### from\_package

```
from_package(package: Module) -> GitInfo | None
```

Create a GitInfo instance from a Griffe package.

Parameters:

- #### **`package`**

  (`Module`) –

  The package to create Git information for.

Returns:

- `GitInfo | None` –

  The GitInfo instance, or None if unknown.

### get\_source\_link

```
get_source_link(
    filepath: str | Path, lineno: int, endlineno: int
) -> str | None
```

Get the source link for the file at the given line numbers.

Returns:

- `str | None` –

  The source link, or None if unknown.
