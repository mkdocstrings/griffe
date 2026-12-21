# Alias

```
Alias(
    name: str,
    target: str | Object | Alias,
    *,
    lineno: int | None = None,
    endlineno: int | None = None,
    runtime: bool = True,
    parent: Module | Class | Alias | None = None,
    inherited: bool = False,
    wildcard_imported: bool = False,
    analysis: Literal["static", "dynamic"] | None = None,
)
```

Bases: `ObjectAliasMixin`

```

              flowchart TD
              griffe.Alias[Alias]
              griffe._internal.mixins.ObjectAliasMixin[ObjectAliasMixin]
              griffe._internal.mixins.GetMembersMixin[GetMembersMixin]
              griffe._internal.mixins.SetMembersMixin[SetMembersMixin]
              griffe._internal.mixins.DelMembersMixin[DelMembersMixin]
              griffe._internal.mixins.SerializationMixin[SerializationMixin]

                              griffe._internal.mixins.ObjectAliasMixin --> griffe.Alias
                                griffe._internal.mixins.GetMembersMixin --> griffe._internal.mixins.ObjectAliasMixin
                
                griffe._internal.mixins.SetMembersMixin --> griffe._internal.mixins.ObjectAliasMixin
                
                griffe._internal.mixins.DelMembersMixin --> griffe._internal.mixins.ObjectAliasMixin
                
                griffe._internal.mixins.SerializationMixin --> griffe._internal.mixins.ObjectAliasMixin
                



              click griffe.Alias href "" "griffe.Alias"
              click griffe._internal.mixins.ObjectAliasMixin href "" "griffe._internal.mixins.ObjectAliasMixin"
              click griffe._internal.mixins.GetMembersMixin href "" "griffe._internal.mixins.GetMembersMixin"
              click griffe._internal.mixins.SetMembersMixin href "" "griffe._internal.mixins.SetMembersMixin"
              click griffe._internal.mixins.DelMembersMixin href "" "griffe._internal.mixins.DelMembersMixin"
              click griffe._internal.mixins.SerializationMixin href "" "griffe._internal.mixins.SerializationMixin"
            
```

This class represents an alias, or indirection, to an object declared in another module.

Aliases represent objects that are in the scope of a module or class, but were imported from another module.

They behave almost exactly like regular objects, to a few exceptions:

- line numbers are those of the alias, not the target
- the path is the alias path, not the canonical one
- the name can be different from the target's
- if the target can be resolved, the kind is the target's kind
- if the target cannot be resolved, the kind becomes [Kind.ALIAS](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Kind</span>")

Parameters:

- ## **`name`**

  (`str`) –

  The alias name.
- ## **`target`**

  (`str | Object | Alias`) –

  If it's a string, the target resolution is delayed until accessing the target property. If it's an object, or even another alias, the target is immediately set.
- ## **`lineno`**

  (`int | None`, default: `None` ) –

  The alias starting line number.
- ## **`endlineno`**

  (`int | None`, default: `None` ) –

  The alias ending line number.
- ## **`runtime`**

  (`bool`, default: `True` ) –

  Whether this alias is present at runtime or not.
- ## **`parent`**

  (`Module | Class | Alias | None`, default: `None` ) –

  The alias parent.
- ## **`inherited`**

  (`bool`, default: `False` ) –

  Whether this alias wraps an inherited member.
- ## **`wildcard_imported`**

  (`bool`, default: `False` ) –

  Whether this alias was created using a wildcard import.
- ## **`analysis`**

  (`Literal['static', 'dynamic'] | None`, default: `None` ) –

  The type of analysis used to load this alias. None means the alias was created manually.

Methods:

- **`__bool__`** –

  An alias is always true-ish.
- **`__delitem__`** –

  Delete a member with its name or path.
- **`__getitem__`** –

  Get a member with its name or path.
- **`__len__`** –

  The length of an alias is always 1.
- **`__setitem__`** –

  Set a member with its name or path.
- **`as_dict`** –

  Return this alias' data as a dictionary.
- **`as_json`** –

  Return this target's data as a JSON string.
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
- **`mro`** –

  Return a list of classes in order corresponding to Python's MRO.
- **`resolve`** –

  Resolve a name within this object's and parents' scope.
- **`resolve_target`** –

  Resolve the target.
- **`set_member`** –

  Set a member on the final target with its name or path.
- **`signature`** –

  Construct the class/function signature.

Attributes:

- **`alias_endlineno`** (`int | None`) –

  The ending line number of the alias.
- **`alias_lineno`** (`int | None`) –

  The starting line number of the alias.
- **`aliases`** (`dict[str, Alias]`) –

  The aliases pointing to this object.
- **`all_members`** (`dict[str, Object | Alias]`) –

  All members (declared and inherited).
- **`analysis`** (`Literal['static', 'dynamic'] | None`) –

  The type of analysis used to load this alias.
- **`annotation`** (`str | Expr | None`) –

  The attribute type annotation.
- **`attributes`** (`dict[str, Attribute]`) –

  The attribute members.
- **`bases`** (`list[Expr | str]`) –

  The class bases.
- **`canonical_path`** (`str`) –

  The full dotted path of this object.
- **`classes`** (`dict[str, Class]`) –

  The class members.
- **`decorators`** (`list[Decorator]`) –

  The class/function decorators.
- **`deleter`** (`Function | None`) –

  The deleter linked to this function (property).
- **`deprecated`** (`str | bool | None`) –

  Whether this alias is deprecated (boolean or deprecation message).
- **`docstring`** (`Docstring | None`) –

  The target docstring.
- **`endlineno`** (`int | None`) –

  The ending line number of the target object.
- **`exports`** (`list[str | ExprName] | None`) –

  The names of the objects exported by this (module) object through the `__all__` variable.
- **`extra`** (`dict`) –

  Namespaced dictionaries storing extra metadata for this object, used by extensions.
- **`filepath`** (`Path | list[Path]`) –

  The file path (or directory list for namespace packages) where this object was defined.
- **`final_target`** (`Object`) –

  The final, resolved target, if possible.
- **`functions`** (`dict[str, Function]`) –

  The function members.
- **`git_info`** (`GitInfo | None`) –

  Get the Git information for this object, if available.
- **`has_docstring`** (`bool`) –

  Whether this alias' target has a non-empty docstring.
- **`has_docstrings`** (`bool`) –

  Whether this alias' target or any of its members has a non-empty docstring.
- **`imports`** (`dict[str, str]`) –

  The other objects imported by this alias' target.
- **`imports_future_annotations`** (`bool`) –

  Whether this module import future annotations.
- **`inherited`** (`bool`) –

  Whether this alias represents an inherited member.
- **`inherited_members`** (`dict[str, Alias]`) –

  Members that are inherited from base classes.
- **`is_alias`** (`bool`) –

  Always true for aliases.
- **`is_attribute`** (`bool`) –

  Whether this object is an attribute.
- **`is_class`** (`bool`) –

  Whether this object is a class.
- **`is_class_private`** (`bool`) –

  Whether this object/alias is class-private (starts with `__` and is a class member).
- **`is_collection`** (`bool`) –

  Always false for aliases.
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

  Whether this method is an `__init__` method.
- **`is_init_module`** (`bool`) –

  Whether this module is an `__init__.py` module.
- **`is_module`** (`bool`) –

  Whether this object is a module.
- **`is_namespace_package`** (`bool`) –

  Whether this module is a namespace package (top folder, no `__init__.py`).
- **`is_namespace_subpackage`** (`bool`) –

  Whether this module is a namespace subpackage.
- **`is_package`** (`bool`) –

  Whether this module is a package (top module).
- **`is_private`** (`bool`) –

  Whether this object/alias is private (starts with `_`) but not special.
- **`is_public`** (`bool`) –

  Whether this object is considered public.
- **`is_special`** (`bool`) –

  Whether this object/alias is special ("dunder" attribute/method, starts and end with `__`).
- **`is_subpackage`** (`bool`) –

  Whether this module is a subpackage.
- **`is_type_alias`** (`bool`) –

  Whether this object is a type alias.
- **`is_wildcard_exposed`** (`bool`) –

  Whether this object/alias is exposed to wildcard imports.
- **`keywords`** (`dict[str, Expr | str]`) –

  The class keywords.
- **`kind`** (`Kind`) –

  The target's kind, or `Kind.ALIAS` if the target cannot be resolved.
- **`labels`** (`set[str]`) –

  The target labels (`property`, `dataclass`, etc.).
- **`lineno`** (`int | None`) –

  The starting line number of the target object.
- **`lines`** (`list[str]`) –

  The lines containing the source of this object.
- **`lines_collection`** (`LinesCollection`) –

  The lines collection attached to this object or its parents.
- **`members`** (`dict[str, Object | Alias]`) –

  The target's members (modules, classes, functions, attributes, type aliases).
- **`module`** (`Module`) –

  The parent module of this object.
- **`modules`** (`dict[str, Module]`) –

  The module members.
- **`modules_collection`** (`ModulesCollection`) –

  The modules collection attached to the alias parents.
- **`name`** (`str`) –

  The alias name.
- **`overloads`** (`dict[str, list[Function]] | list[Function] | None`) –

  The overloaded signatures declared in this class/module or for this function.
- **`package`** (`Module`) –

  The absolute top module (the package) of this object.
- **`parameters`** (`Parameters`) –

  The parameters of the current function or class constructor.
- **`parent`** (`Module | Class | Alias | None`) –

  The parent of this alias.
- **`path`** (`str`) –

  The dotted path / import path of this object.
- **`public`** (`bool | None`) –

  Whether this alias is public.
- **`relative_filepath`** (`Path`) –

  The file path where this object was defined, relative to the current working directory.
- **`relative_package_filepath`** (`Path`) –

  The file path where this object was defined, relative to the top module path.
- **`resolved`** (`bool`) –

  Whether this alias' target is resolved.
- **`resolved_bases`** (`list[Object]`) –

  Resolved class bases.
- **`returns`** (`str | Expr | None`) –

  The function return type annotation.
- **`runtime`** (`bool`) –

  Whether this alias is available at runtime.
- **`setter`** (`Function | None`) –

  The setter linked to this function (property).
- **`source`** (`str`) –

  The source code of this object.
- **`source_link`** (`str | None`) –

  Get the source link for this object, if available.
- **`target`** (`Object | Alias`) –

  The resolved target (actual object), if possible.
- **`target_path`** (`str`) –

  The path of this alias' target.
- **`type_aliases`** (`dict[str, TypeAlias]`) –

  The type alias members.
- **`type_parameters`** (`TypeParameters`) –

  The target type parameters.
- **`value`** (`str | Expr | None`) –

  The attribute or type alias value.
- **`wildcard`** (`str | None`) –

  The module on which the wildcard import is performed (if any).
- **`wildcard_imported`** (`bool`) –

  Whether this alias was created using a wildcard import.

## alias\_endlineno

```
alias_endlineno: int | None = endlineno
```

The ending line number of the alias.

## alias\_lineno

```
alias_lineno: int | None = lineno
```

The starting line number of the alias.

## aliases

```
aliases: dict[str, Alias]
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

The type of analysis used to load this alias.

None means the alias was created manually.

## annotation

```
annotation: str | Expr | None
```

The attribute type annotation.

## attributes

```
attributes: dict[str, Attribute]
```

The attribute members.

This method is part of the consumer API: do not use when producing Griffe trees!

## bases

```
bases: list[Expr | str]
```

The class bases.

See also: [`Class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Class</span>"), [`resolved_bases`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.resolved_bases> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">resolved_bases</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`mro`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.mro> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">mro</span>").

## canonical\_path

```
canonical_path: str
```

The full dotted path of this object.

The canonical path is the path where the object was defined (not imported).

See also: [`path`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.path> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">path</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## classes

```
classes: dict[str, Class]
```

The class members.

This method is part of the consumer API: do not use when producing Griffe trees!

## decorators

```
decorators: list[Decorator]
```

The class/function decorators.

See also: [`Function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Function</span>"), [`Class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Class</span>").

## deleter

```
deleter: Function | None
```

The deleter linked to this function (property).

## deprecated

```
deprecated: str | bool | None = None
```

Whether this alias is deprecated (boolean or deprecation message).

## docstring

```
docstring: Docstring | None
```

The target docstring.

See also: [`has_docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.has_docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`has_docstrings`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.has_docstrings> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstrings</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## endlineno

```
endlineno: int | None
```

The ending line number of the target object.

See also: [`lineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.lineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>       <small class=\"doc doc-label doc-label-writable\"><code>writable</code></small>   </span>").

## exports

```
exports: list[str | ExprName] | None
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
extra: dict
```

Namespaced dictionaries storing extra metadata for this object, used by extensions.

## filepath

```
filepath: Path | list[Path]
```

The file path (or directory list for namespace packages) where this object was defined.

See also: [`relative_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.relative_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`relative_package_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.relative_package_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_package_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## final\_target

```
final_target: Object
```

The final, resolved target, if possible.

This will iterate through the targets until a non-alias object is found.

See also: [`target`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.target> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">target</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>       <small class=\"doc doc-label doc-label-writable\"><code>writable</code></small>   </span>"), [`resolve_target`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.resolve_target> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">resolve_target</span>"), [`resolved`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.resolved> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">resolved</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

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

Get the Git information for this object, if available.

## has\_docstring

```
has_docstring: bool
```

Whether this alias' target has a non-empty docstring.

See also: [`has_docstrings`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.has_docstrings> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstrings</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>       <small class=\"doc doc-label doc-label-writable\"><code>writable</code></small>   </span>").

## has\_docstrings

```
has_docstrings: bool
```

Whether this alias' target or any of its members has a non-empty docstring.

See also: [`has_docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.has_docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>       <small class=\"doc doc-label doc-label-writable\"><code>writable</code></small>   </span>").

## imports

```
imports: dict[str, str]
```

The other objects imported by this alias' target.

Keys are the names within the object (`from ... import ... as AS_NAME`), while the values are the actual names of the objects (`from ... import REAL_NAME as ...`).

See also: [`is_imported`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_imported> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_imported</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## imports\_future\_annotations

```
imports_future_annotations: bool
```

Whether this module import future annotations.

## inherited

```
inherited: bool = inherited
```

Whether this alias represents an inherited member.

## inherited\_members

```
inherited_members: dict[str, Alias]
```

Members that are inherited from base classes.

Each inherited member of the target will be wrapped in an alias, to preserve correct object access paths.

This method is part of the consumer API: do not use when producing Griffe trees!

See also: [`members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## is\_alias

```
is_alias: bool = True
```

Always true for aliases.

## is\_attribute

```
is_attribute: bool
```

Whether this object is an attribute.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

## is\_class

```
is_class: bool
```

Whether this object is a class.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

## is\_class\_private

```
is_class_private: bool
```

Whether this object/alias is class-private (starts with `__` and is a class member).

## is\_collection

```
is_collection: bool = False
```

Always false for aliases.

See also: [`ModulesCollection`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/loaders/index.md#griffe.ModulesCollection> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">ModulesCollection</span>").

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

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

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

Whether this method is an `__init__` method.

## is\_init\_module

```
is_init_module: bool
```

Whether this module is an `__init__.py` module.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## is\_module

```
is_module: bool
```

Whether this object is a module.

See also: [`is_init_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_init_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_init_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

## is\_namespace\_package

```
is_namespace_package: bool
```

Whether this module is a namespace package (top folder, no `__init__.py`).

See also: [`is_namespace_subpackage`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_namespace_subpackage> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_namespace_subpackage</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## is\_namespace\_subpackage

```
is_namespace_subpackage: bool
```

Whether this module is a namespace subpackage.

See also: [`is_namespace_package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_namespace_package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_namespace_package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## is\_package

```
is_package: bool
```

Whether this module is a package (top module).

See also: [`is_subpackage`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_subpackage> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_subpackage</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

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

Whether this module is a subpackage.

See also: [`is_package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## is\_type\_alias

```
is_type_alias: bool
```

Whether this object is a type alias.

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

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

## keywords

```
keywords: dict[str, Expr | str]
```

The class keywords.

## kind

```
kind: Kind
```

The target's kind, or `Kind.ALIAS` if the target cannot be resolved.

See also: [`is_kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>").

## labels

```
labels: set[str]
```

The target labels (`property`, `dataclass`, etc.).

See also: [`has_labels`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.has_labels> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">has_labels</span>").

## lineno

```
lineno: int | None
```

The starting line number of the target object.

See also: [`endlineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.endlineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">endlineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>       <small class=\"doc doc-label doc-label-writable\"><code>writable</code></small>   </span>").

## lines

```
lines: list[str]
```

The lines containing the source of this object.

See also: [`source`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.source> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">source</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`lines_collection`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.lines_collection> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines_collection</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## lines\_collection

```
lines_collection: LinesCollection
```

The lines collection attached to this object or its parents.

See also: [`lines`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.lines> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`source`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.source> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">source</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Raises:

- `ValueError` –

  When no modules collection can be found in the object or its parents.

## members

```
members: dict[str, Object | Alias]
```

The target's members (modules, classes, functions, attributes, type aliases).

See also: [`inherited_members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.inherited_members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">inherited_members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`get_member`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.get_member> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">get_member</span>"), [`set_member`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.set_member> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">set_member</span>"), [`filter_members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.filter_members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">filter_members</span>").

## module

```
module: Module
```

The parent module of this object.

See also: [`package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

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

The modules collection attached to the alias parents.

## name

```
name: str = name
```

The alias name.

## overloads

```
overloads: dict[str, list[Function]] | list[Function] | None
```

The overloaded signatures declared in this class/module or for this function.

## package

```
package: Module
```

The absolute top module (the package) of this object.

See also: [`module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## parameters

```
parameters: Parameters
```

The parameters of the current function or class constructor.

This property can fetch inherited members, and therefore is part of the consumer API: do not use when producing Griffe trees!

## parent

```
parent: Module | Class | Alias | None
```

The parent of this alias.

## path

```
path: str
```

The dotted path / import path of this object.

See also: [`canonical_path`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.canonical_path> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">canonical_path</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## public

```
public: bool | None
```

Whether this alias is public.

## relative\_filepath

```
relative_filepath: Path
```

The file path where this object was defined, relative to the current working directory.

If this object's file path is not relative to the current working directory, return its absolute path.

See also: [`filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`relative_package_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.relative_package_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_package_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Raises:

- `ValueError` –

  When the relative path could not be computed.

## relative\_package\_filepath

```
relative_package_filepath: Path
```

The file path where this object was defined, relative to the top module path.

See also: [`filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`relative_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.relative_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Raises:

- `ValueError` –

  When the relative path could not be computed.

## resolved

```
resolved: bool
```

Whether this alias' target is resolved.

## resolved\_bases

```
resolved_bases: list[Object]
```

Resolved class bases.

This method is part of the consumer API: do not use when producing Griffe trees!

## returns

```
returns: str | Expr | None
```

The function return type annotation.

## runtime

```
runtime: bool = runtime
```

Whether this alias is available at runtime.

## setter

```
setter: Function | None
```

The setter linked to this function (property).

## source

```
source: str
```

The source code of this object.

See also: [`lines`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.lines> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`lines_collection`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.lines_collection> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines_collection</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## source\_link

```
source_link: str | None
```

Get the source link for this object, if available.

## target

```
target: Object | Alias
```

The resolved target (actual object), if possible.

Upon accessing this property, if the target is not already resolved, a lookup is done using the modules collection to find the target.

See also: [`final_target`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.final_target> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">final_target</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`resolve_target`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.resolve_target> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">resolve_target</span>"), [`resolved`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.resolved> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">resolved</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

## target\_path

```
target_path: str
```

The path of this alias' target.

## type\_aliases

```
type_aliases: dict[str, TypeAlias]
```

The type alias members.

This method is part of the consumer API: do not use when producing Griffe trees!

## type\_parameters

```
type_parameters: TypeParameters
```

The target type parameters.

## value

```
value: str | Expr | None
```

The attribute or type alias value.

## wildcard

```
wildcard: str | None
```

The module on which the wildcard import is performed (if any).

See also: [`GriffeLoader.expand_wildcards`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/loaders/index.md#griffe.GriffeLoader.expand_wildcards> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">expand_wildcards</span>").

## wildcard\_imported

```
wildcard_imported: bool = wildcard_imported
```

Whether this alias was created using a wildcard import.

## \_\_bool\_\_

```
__bool__() -> bool
```

An alias is always true-ish.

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

The length of an alias is always 1.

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
as_dict(
    *, full: bool = False, **kwargs: Any
) -> dict[str, Any]
```

Return this alias' data as a dictionary.

See also: [`as_json`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.as_json> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">as_json</span>").

Parameters:

- ### **`full`**

  (`bool`, default: `False` ) –

  Whether to return full info, or just base info.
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

Return this target's data as a JSON string.

See also: [`as_dict`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.as_dict> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">as_dict</span>").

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

See also: [`members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`get_member`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.get_member> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">get_member</span>"), [`set_member`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.set_member> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">set_member</span>").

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

See also: [`labels`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.labels> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">labels</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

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

See also: [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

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

## mro

```
mro() -> list[Class]
```

Return a list of classes in order corresponding to Python's MRO.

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

## resolve\_target

```
resolve_target() -> None
```

Resolve the target.

See also: [`target`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.target> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">target</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>       <small class=\"doc doc-label doc-label-writable\"><code>writable</code></small>   </span>"), [`final_target`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.final_target> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">final_target</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`resolved`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.resolved> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">resolved</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>").

Raises:

- `AliasResolutionError` –

  When the target cannot be resolved. It happens when the target does not exist, or could not be loaded (unhandled dynamic object?), or when the target is from a module that was not loaded and added to the collection.
- `CyclicAliasError` –

  When the resolved target is the alias itself.

## set\_member

```
set_member(
    key: str | Sequence[str], value: Object | Alias
) -> None
```

Set a member on the final target with its name or path.

This method is part of the producer API: you can use it safely while building Griffe trees (for example in Griffe extensions).

Parameters:

- ### **`key`**

  (`str | Sequence[str]`) –

  The name or path of the member.
- ### **`value`**

  (`Object | Alias`) –

  The member.

## signature

```
signature(
    *, return_type: bool = False, name: str | None = None
) -> str
```

Construct the class/function signature.

Parameters:

- ### **`return_type`**

  (`bool`, default: `False` ) –

  Whether to include the return type in the signature.
- ### **`name`**

  (`str | None`, default: `None` ) –

  The name of the class/function to use in the signature.

Returns:

- `str` –

  A string representation of the class/function signature.
