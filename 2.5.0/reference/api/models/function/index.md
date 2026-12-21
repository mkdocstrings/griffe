# Function

```
Function(
    *args: Any,
    parameters: Parameters | None = None,
    returns: str | Expr | None = None,
    decorators: list[Decorator] | None = None,
    **kwargs: Any,
)
```

Bases: `Object`

```

              flowchart TD
              griffe.Function[Function]
              griffe._internal.models.Object[Object]
              griffe._internal.mixins.ObjectAliasMixin[ObjectAliasMixin]
              griffe._internal.mixins.GetMembersMixin[GetMembersMixin]
              griffe._internal.mixins.SetMembersMixin[SetMembersMixin]
              griffe._internal.mixins.DelMembersMixin[DelMembersMixin]
              griffe._internal.mixins.SerializationMixin[SerializationMixin]

                              griffe._internal.models.Object --> griffe.Function
                                griffe._internal.mixins.ObjectAliasMixin --> griffe._internal.models.Object
                                griffe._internal.mixins.GetMembersMixin --> griffe._internal.mixins.ObjectAliasMixin
                
                griffe._internal.mixins.SetMembersMixin --> griffe._internal.mixins.ObjectAliasMixin
                
                griffe._internal.mixins.DelMembersMixin --> griffe._internal.mixins.ObjectAliasMixin
                
                griffe._internal.mixins.SerializationMixin --> griffe._internal.mixins.ObjectAliasMixin
                




              click griffe.Function href "" "griffe.Function"
              click griffe._internal.models.Object href "" "griffe._internal.models.Object"
              click griffe._internal.mixins.ObjectAliasMixin href "" "griffe._internal.mixins.ObjectAliasMixin"
              click griffe._internal.mixins.GetMembersMixin href "" "griffe._internal.mixins.GetMembersMixin"
              click griffe._internal.mixins.SetMembersMixin href "" "griffe._internal.mixins.SetMembersMixin"
              click griffe._internal.mixins.DelMembersMixin href "" "griffe._internal.mixins.DelMembersMixin"
              click griffe._internal.mixins.SerializationMixin href "" "griffe._internal.mixins.SerializationMixin"
            
```

The class representing a Python function.

Parameters:

- ## **`*args`**

  (`Any`, default: `()` ) –

  See [`griffe.Object`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Object</span>").
- ## **`parameters`**

  (`Parameters | None`, default: `None` ) –

  The function parameters.
- ## **`returns`**

  (`str | Expr | None`, default: `None` ) –

  The function return annotation.
- ## **`decorators`**

  (`list[Decorator] | None`, default: `None` ) –

  The function decorators, if any.
- ## **`**kwargs`**

  (`Any`, default: `{}` ) –

  See [`griffe.Object`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Object</span>").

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

  Return this function's data as a dictionary.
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
- **`signature`** –

  Construct the function signature.

Attributes:

- **`aliases`** (`dict[str, Alias]`) –

  The aliases pointing to this object.
- **`all_members`** (`dict[str, Object | Alias]`) –

  All members (declared and inherited).
- **`analysis`** (`Literal['static', 'dynamic'] | None`) –

  The type of analysis used to load this object.
- **`annotation`** (`str | Expr | None`) –

  The type annotation of the returned value.
- **`attributes`** (`dict[str, Attribute]`) –

  The attribute members.
- **`canonical_path`** (`str`) –

  The full dotted path of this object.
- **`classes`** (`dict[str, Class]`) –

  The class members.
- **`decorators`** (`list[Decorator]`) –

  The function decorators.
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
- **`kind`** –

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
- **`overloads`** (`list[Function] | None`) –

  The overloaded signatures of this function.
- **`package`** (`Module`) –

  The absolute top module (the package) of this object.
- **`parameters`** (`Parameters`) –

  The function parameters.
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
- **`returns`** (`str | Expr | None`) –

  The function return type annotation.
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

## aliases

```
aliases: dict[str, Alias] = {}
```

The aliases pointing to this object.

## all\_members

```
all_members: dict[str, Object | Alias]
```

All members (declared and inherited).

This method is part of the consumer API: do not use when producing Griffe trees!

## analysis

```
analysis: Literal['static', 'dynamic'] | None = analysis
```

The type of analysis used to load this object.

None means the object was created manually.

## annotation

```
annotation: str | Expr | None
```

The type annotation of the returned value.

## attributes

```
attributes: dict[str, Attribute]
```

The attribute members.

This method is part of the consumer API: do not use when producing Griffe trees!

## canonical\_path

```
canonical_path: str
```

The full dotted path of this object.

The canonical path is the path where the object was defined (not imported).

See also: [`path`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.path> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">path</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## classes

```
classes: dict[str, Class]
```

The class members.

This method is part of the consumer API: do not use when producing Griffe trees!

## decorators

```
decorators: list[Decorator] = decorators or []
```

The function decorators.

## deprecated

```
deprecated: bool | str | None = None
```

Whether this object is deprecated (boolean or deprecation message).

## docstring

```
docstring: Docstring | None = docstring
```

The object docstring.

See also: [`has_docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`has_docstrings`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_docstrings> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstrings</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## endlineno

```
endlineno: int | None = endlineno
```

The ending line number of the object.

See also: [`lineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

## exports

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

## extra

```
extra: dict[str, dict[str, Any]] = defaultdict(dict)
```

Namespaced dictionaries storing extra metadata for this object, used by extensions.

## filepath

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

## functions

```
functions: dict[str, Function]
```

The function members.

This method is part of the consumer API: do not use when producing Griffe trees!

## git\_info

```
git_info: GitInfo | None
```

Git information for this object, if available.

## has\_docstring

```
has_docstring: bool
```

Whether this object has a docstring (empty or not).

See also: [`docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`has_docstrings`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_docstrings> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstrings</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## has\_docstrings

```
has_docstrings: bool
```

Whether this object or any of its members has a docstring (empty or not).

Inherited members are not considered. Imported members are not considered, unless they are also public.

See also: [`docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`has_docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## imports

```
imports: dict[str, str] = {}
```

The other objects imported by this object.

Keys are the names within the object (`from ... import ... as AS_NAME`), while the values are the actual names of the objects (`from ... import REAL_NAME as ...`).

## inherited

```
inherited: bool = False
```

Always false for objects.

Only aliases can be marked as inherited.

## inherited\_members

```
inherited_members: dict[str, Alias]
```

Members that are inherited from base classes.

This method is part of the consumer API: do not use when producing Griffe trees!

See also: [`members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

## is\_alias

```
is_alias: bool = False
```

Always false for objects.

## is\_attribute

```
is_attribute: bool
```

Whether this object is an attribute.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

## is\_class

```
is_class: bool
```

Whether this object is a class.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

## is\_class\_private

```
is_class_private: bool
```

Whether this object/alias is class-private (starts with `__` and is a class member).

## is\_collection

```
is_collection: bool = False
```

Always false for objects.

## is\_deprecated

```
is_deprecated: bool
```

Whether this object is deprecated.

## is\_exported

```
is_exported: bool
```

Whether this object/alias is exported (listed in `__all__`).

## is\_function

```
is_function: bool
```

Whether this object is a function.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

## is\_generic

```
is_generic: bool
```

Whether this object is generic.

## is\_imported

```
is_imported: bool
```

Whether this object/alias was imported from another module.

## is\_init\_method

```
is_init_method: bool
```

Whether this function is an `__init__` method.

## is\_init\_module

```
is_init_module: bool
```

Whether this object is an `__init__.py` module.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## is\_module

```
is_module: bool
```

Whether this object is a module.

See also: [`is_init_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_init_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_init_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

## is\_namespace\_package

```
is_namespace_package: bool
```

Whether this object is a namespace package (top folder, no `__init__.py`).

See also: [`is_namespace_subpackage`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_namespace_subpackage> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_namespace_subpackage</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## is\_namespace\_subpackage

```
is_namespace_subpackage: bool
```

Whether this object is a namespace subpackage.

See also: [`is_namespace_package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_namespace_package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_namespace_package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## is\_package

```
is_package: bool
```

Whether this object is a package (top module).

See also: [`is_subpackage`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_subpackage> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_subpackage</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## is\_private

```
is_private: bool
```

Whether this object/alias is private (starts with `_`) but not special.

## is\_public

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

## is\_special

```
is_special: bool
```

Whether this object/alias is special ("dunder" attribute/method, starts and end with `__`).

## is\_subpackage

```
is_subpackage: bool
```

Whether this object is a subpackage.

See also: [`is_package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## is\_type\_alias

```
is_type_alias: bool
```

Whether this object is a type alias.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

## is\_wildcard\_exposed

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

## kind

```
kind = Kind.FUNCTION
```

The object kind.

## labels

```
labels: set[str] = set()
```

The object labels (`property`, `dataclass`, etc.).

See also: [`has_labels`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_labels> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">has_labels</span>").

## lineno

```
lineno: int | None = lineno
```

The starting line number of the object.

See also: [`endlineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.endlineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">endlineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

## lines

```
lines: list[str]
```

The lines containing the source of this object.

See also: [`lines_collection`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lines_collection> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines_collection</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`source`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.source> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">source</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## lines\_collection

```
lines_collection: LinesCollection
```

The lines collection attached to this object or its parents.

See also: [`lines`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lines> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`source`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.source> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">source</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Raises:

- `ValueError` –

  When no modules collection can be found in the object or its parents.

## members

```
members: dict[str, Object | Alias] = {}
```

The object members (modules, classes, functions, attributes, type aliases).

See also: [`inherited_members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.inherited_members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">inherited_members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`get_member`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.get_member> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">get_member</span>"), [`set_member`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.set_member> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">set_member</span>"), [`filter_members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.filter_members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">filter_members</span>").

## module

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

## modules

```
modules: dict[str, Module]
```

The module members.

This method is part of the consumer API: do not use when producing Griffe trees!

## modules\_collection

```
modules_collection: ModulesCollection
```

The modules collection attached to this object or its parents.

Raises:

- `ValueError` –

  When no modules collection can be found in the object or its parents.

## name

```
name: str = name
```

The object name.

## overloads

```
overloads: list[Function] | None = None
```

The overloaded signatures of this function.

## package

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

## parameters

```
parameters: Parameters = parameters or Parameters()
```

The function parameters.

## parent

```
parent: Module | Class | None = parent
```

The parent of the object (none if top module).

## path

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

## public

```
public: bool | None = None
```

Whether this object is public.

## relative\_filepath

```
relative_filepath: Path
```

The file path where this object was defined, relative to the current working directory.

If this object's file path is not relative to the current working directory, return its absolute path.

See also: [`filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`relative_package_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.relative_package_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_package_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Raises:

- `ValueError` –

  When the relative path could not be computed.

## relative\_package\_filepath

```
relative_package_filepath: Path
```

The file path where this object was defined, relative to the top module path.

See also: [`filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`relative_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.relative_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Raises:

- `ValueError` –

  When the relative path could not be computed.

## returns

```
returns: str | Expr | None = returns
```

The function return type annotation.

## runtime

```
runtime: bool = runtime
```

Whether this object is available at runtime.

Typically, type-guarded objects (under an `if TYPE_CHECKING` condition) are not available at runtime.

## source

```
source: str
```

The source code of this object.

See also: [`lines`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lines> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`lines_collection`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lines_collection> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines_collection</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## source\_link

```
source_link: str | None
```

Source link for this object, if available.

## type\_aliases

```
type_aliases: dict[str, TypeAlias]
```

The type alias members.

This method is part of the consumer API: do not use when producing Griffe trees!

## type\_parameters

```
type_parameters: TypeParameters = (
    type_parameters or TypeParameters()
)
```

The object type parameters.

## \_\_bool\_\_

```
__bool__() -> bool
```

An object is always true-ish.

## \_\_delitem\_\_

```
__delitem__(key: str | Sequence[str]) -> None
```

Delete a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Members will be looked up in both declared members and inherited ones, triggering computation of the latter.

Parameters:

- ### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> del griffe_object["foo"]
>>> del griffe_object["path.to.bar"]
>>> del griffe_object[("path", "to", "qux")]
```

## \_\_getitem\_\_

```
__getitem__(key: str | Sequence[str]) -> Any
```

Get a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Members will be looked up in both declared members and inherited ones, triggering computation of the latter.

Parameters:

- ### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> foo = griffe_object["foo"]
>>> bar = griffe_object["path.to.bar"]
>>> qux = griffe_object[("path", "to", "qux")]
```

## \_\_len\_\_

```
__len__() -> int
```

The number of members in this object, recursively.

## \_\_setitem\_\_

```
__setitem__(
    key: str | Sequence[str], value: Object | Alias
) -> None
```

Set a member with its name or path.

This method is part of the consumer API: do not use when producing Griffe trees!

Parameters:

- ### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.
- ### **`value`**

  (`Object | Alias`) –

  The member.

Examples:

```
>>> griffe_object["foo"] = foo
>>> griffe_object["path.to.bar"] = bar
>>> griffe_object[("path", "to", "qux")] = qux
```

## as\_dict

```
as_dict(**kwargs: Any) -> dict[str, Any]
```

Return this function's data as a dictionary.

See also: [`as_json`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function.as_json> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">as_json</span>").

Parameters:

- ### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional serialization options.

Returns:

- `dict[str, Any]` –

  A dictionary.

## as\_json

```
as_json(*, full: bool = False, **kwargs: Any) -> str
```

Return this object's data as a JSON string.

Parameters:

- ### **`full`**

  (`bool`, default: `False` ) –

  Whether to return full info, or just base info.
- ### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional serialization options passed to encoder.

Returns:

- `str` –

  A JSON string.

## del\_member

```
del_member(key: str | Sequence[str]) -> None
```

Delete a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Members will be looked up in declared members only, not inherited ones.

Parameters:

- ### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> griffe_object.del_member("foo")
>>> griffe_object.del_member("path.to.bar")
>>> griffe_object.del_member(("path", "to", "qux"))
```

## filter\_members

```
filter_members(
    *predicates: Callable[[Object | Alias], bool],
) -> dict[str, Object | Alias]
```

Filter and return members based on predicates.

See also: [`members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

Parameters:

- ### **`*predicates`**

  (`Callable[[Object | Alias], bool]`, default: `()` ) –

  A list of predicates, i.e. callables accepting a member as argument and returning a boolean.

Returns:

- `dict[str, Object | Alias]` –

  A dictionary of members.

## from\_json

```
from_json(json_string: str, **kwargs: Any) -> _ObjType
```

Create an instance of this class from a JSON string.

Parameters:

- ### **`json_string`**

  (`str`) –

  JSON to decode into Object.
- ### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional options passed to decoder.

Returns:

- `_ObjType` –

  An Object instance.

Raises:

- `TypeError` –

  When the json\_string does not represent and object of the class from which this classmethod has been called.

## get\_member

```
get_member(key: str | Sequence[str]) -> Any
```

Get a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Members will be looked up in declared members only, not inherited ones.

Parameters:

- ### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.

Examples:

```
>>> foo = griffe_object["foo"]
>>> bar = griffe_object["path.to.bar"]
>>> bar = griffe_object[("path", "to", "bar")]
```

## has\_labels

```
has_labels(*labels: str) -> bool
```

Tell if this object has all the given labels.

See also: [`labels`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.labels> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">labels</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

Parameters:

- ### **`*labels`**

  (`str`, default: `()` ) –

  Labels that must be present.

Returns:

- `bool` –

  True or False.

## is\_kind

```
is_kind(kind: str | Kind | set[str | Kind]) -> bool
```

Tell if this object is of the given kind.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

Parameters:

- ### **`kind`**

  (`str | Kind | set[str | Kind]`) –

  An instance or set of kinds (strings or enumerations).

Raises:

- `ValueError` –

  When an empty set is given as argument.

Returns:

- `bool` –

  True or False.

## resolve

```
resolve(name: str) -> str
```

Resolve a name within this object's and parents' scope.

Parameters:

- ### **`name`**

  (`str`) –

  The name to resolve.

Raises:

- `NameResolutionError` –

  When the name could not be resolved.

Returns:

- `str` –

  The resolved name.

## set\_member

```
set_member(
    key: str | Sequence[str], value: Object | Alias
) -> None
```

Set a member with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Parameters:

- ### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.
- ### **`value`**

  (`Object | Alias`) –

  The member.

Examples:

```
>>> griffe_object.set_member("foo", foo)
>>> griffe_object.set_member("path.to.bar", bar)
>>> griffe_object.set_member(("path", "to", "qux"), qux)
```

## signature

```
signature(
    *, return_type: bool = True, name: str | None = None
) -> str
```

Construct the function signature.

Parameters:

- ### **`return_type`**

  (`bool`, default: `True` ) –

  Whether to include the return type in the signature.
- ### **`name`**

  (`str | None`, default: `None` ) –

  The name of the function to use in the signature.

Returns:

- `str` –

  A string representation of the function signature.

## Parameters

```
Parameters(*parameters: Parameter)
```

This class is a container for parameters.

It allows to get parameters using their position (index) or their name:

```
>>> parameters = Parameters(Parameter("hello"))
>>> parameters[0] is parameters["hello"]
True
```

See also: [`Parameter`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Parameter> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Parameter</span>").

Parameters:

- ### **`*parameters`**

  (`Parameter`, default: `()` ) –

  The initial parameters to add to the container.

Methods:

- **`__contains__`** –

  Whether a parameter with the given name is present.
- **`__delitem__`** –

  Delete a parameter by index or name.
- **`__getitem__`** –

  Get a parameter by index or name.
- **`__iter__`** –

  Iterate over the parameters, in order.
- **`__len__`** –

  The number of parameters.
- **`__setitem__`** –

  Set a parameter by index or name.
- **`add`** –

  Add a parameter to the container.

### \_\_contains\_\_

```
__contains__(param_name: str)
```

Whether a parameter with the given name is present.

### \_\_delitem\_\_

```
__delitem__(name_or_index: int | str) -> None
```

Delete a parameter by index or name.

### \_\_getitem\_\_

```
__getitem__(name_or_index: int | str) -> Parameter
```

Get a parameter by index or name.

### \_\_iter\_\_

```
__iter__()
```

Iterate over the parameters, in order.

### \_\_len\_\_

```
__len__()
```

The number of parameters.

### \_\_setitem\_\_

```
__setitem__(
    name_or_index: int | str, parameter: Parameter
) -> None
```

Set a parameter by index or name.

### add

```
add(parameter: Parameter) -> None
```

Add a parameter to the container.

Parameters:

- #### **`parameter`**

  (`Parameter`) –

  The function parameter to add.

Raises:

- `ValueError` –

  When a parameter with the same name is already present.

## Parameter

```
Parameter(
    name: str,
    *,
    annotation: str | Expr | None = None,
    kind: ParameterKind | None = None,
    default: str | Expr | None = None,
    docstring: Docstring | None = None,
)
```

This class represent a function parameter.

See also: [`Parameters`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Parameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Parameters</span>").

Parameters:

- ### **`name`**

  (`str`) –

  The parameter name, without leading stars (`*` or `**`).
- ### **`annotation`**

  (`str | Expr | None`, default: `None` ) –

  The parameter annotation, if any.
- ### **`kind`**

  (`ParameterKind | None`, default: `None` ) –

  The parameter kind.
- ### **`default`**

  (`str | Expr | None`, default: `None` ) –

  The parameter default, if any.
- ### **`docstring`**

  (`Docstring | None`, default: `None` ) –

  The parameter docstring.

Methods:

- **`__eq__`** –

  Parameters are equal if all their attributes except `docstring` and `function` are equal.
- **`as_dict`** –

  Return this parameter's data as a dictionary.

Attributes:

- **`annotation`** (`str | Expr | None`) –

  The parameter type annotation.
- **`default`** (`str | Expr | None`) –

  The parameter default value.
- **`docstring`** (`Docstring | None`) –

  The parameter docstring.
- **`function`** (`Function | None`) –

  The parent function of the parameter.
- **`kind`** (`ParameterKind | None`) –

  The parameter kind.
- **`name`** (`str`) –

  The parameter name.
- **`required`** (`bool`) –

  Whether this parameter is required.

### annotation

```
annotation: str | Expr | None = annotation
```

The parameter type annotation.

### default

```
default: str | Expr | None = default
```

The parameter default value.

### docstring

```
docstring: Docstring | None = docstring
```

The parameter docstring.

### function

```
function: Function | None = None
```

The parent function of the parameter.

### kind

```
kind: ParameterKind | None = kind
```

The parameter kind.

### name

```
name: str = name
```

The parameter name.

### required

```
required: bool
```

Whether this parameter is required.

### \_\_eq\_\_

```
__eq__(value: object) -> bool
```

Parameters are equal if all their attributes except `docstring` and `function` are equal.

### as\_dict

```
as_dict(
    *, full: bool = False, **kwargs: Any
) -> dict[str, Any]
```

Return this parameter's data as a dictionary.

Parameters:

- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional serialization options.

Returns:

- `dict[str, Any]` –

  A dictionary.

## ParameterKind

Bases: `StrEnum`

```

              flowchart TD
              griffe.ParameterKind[ParameterKind]

              

              click griffe.ParameterKind href "" "griffe.ParameterKind"
            
```

Enumeration of the different parameter kinds.

Attributes:

- **`keyword_only`** –

  Keyword-only parameter.
- **`positional_only`** –

  Positional-only parameter.
- **`positional_or_keyword`** –

  Positional or keyword parameter.
- **`var_keyword`** –

  Variadic keyword parameter.
- **`var_positional`** –

  Variadic positional parameter.

### keyword\_only

```
keyword_only = 'keyword-only'
```

Keyword-only parameter.

### positional\_only

```
positional_only = 'positional-only'
```

Positional-only parameter.

### positional\_or\_keyword

```
positional_or_keyword = 'positional or keyword'
```

Positional or keyword parameter.

### var\_keyword

```
var_keyword = 'variadic keyword'
```

Variadic keyword parameter.

### var\_positional

```
var_positional = 'variadic positional'
```

Variadic positional parameter.

## ParametersType

```
ParametersType = list[
    tuple[
        str,
        ast.AST | None,
        ParameterKind,
        str | ast.AST | None,
    ]
]
```

Type alias for the list of parameters of a function.

## Decorator

```
Decorator(
    value: str | Expr,
    *,
    lineno: int | None,
    endlineno: int | None,
)
```

This class represents decorators.

Parameters:

- ### **`value`**

  (`str | Expr`) –

  The decorator code.
- ### **`lineno`**

  (`int | None`) –

  The starting line number.
- ### **`endlineno`**

  (`int | None`) –

  The ending line number.

Methods:

- **`as_dict`** –

  Return this decorator's data as a dictionary.

Attributes:

- **`callable_path`** (`str`) –

  The path of the callable used as decorator.
- **`endlineno`** (`int | None`) –

  The ending line number of the decorator.
- **`lineno`** (`int | None`) –

  The starting line number of the decorator.
- **`value`** (`str | Expr`) –

  The decorator value (as a Griffe expression or string).

### callable\_path

```
callable_path: str
```

The path of the callable used as decorator.

### endlineno

```
endlineno: int | None = endlineno
```

The ending line number of the decorator.

### lineno

```
lineno: int | None = lineno
```

The starting line number of the decorator.

### value

```
value: str | Expr = value
```

The decorator value (as a Griffe expression or string).

### as\_dict

```
as_dict(**kwargs: Any) -> dict[str, Any]
```

Return this decorator's data as a dictionary.

Parameters:

- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional serialization options.

Returns:

- `dict[str, Any]` –

  A dictionary.
