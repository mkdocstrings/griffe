# Navigating APIs

Griffe loads API data into data models. These models provide various attributes and methods to access or update specific fields. The different models are:

- [`Module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/module/index.md#griffe.Module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Module</span>"), representing Python modules;
- [`Class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Class</span>"), representing Python classes;
- [`Function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Function</span>"), representing Python functions and class methods;
- [`Attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/attribute/index.md#griffe.Attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Attribute</span>"), representing object attributes that weren't identified as modules, classes or functions;
- [`Type Alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/type_alias/index.md#griffe.TypeAlias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">TypeAlias</span>"), representing Python type aliases;
- [`Alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Alias</span>"), representing indirections such as imported objects or class members inherited from parent classes.

When [loading an object](<https://mkdocstrings.github.io/griffe/2.5.0/guide/users/loading/index.md>), Griffe will give you back an instance of one of these models. A few examples:

```
>>> import griffe
>>> type(griffe.load("markdown"))
<class 'griffe._internal.models.Module'>
>>> type(griffe.load("markdown.core.Markdown"))
<class 'griffe._internal.models.Class'>
>>> type(griffe.load("markdown.Markdown"))
<class 'griffe._internal.models.Alias'>
>>> type(griffe.load("markdown.core.markdown"))
<class 'griffe._internal.models.Function'>
>>> type(griffe.load("markdown.markdown"))
<class 'griffe._internal.models.Alias'>
>>> type(griffe.load("markdown.Markdown.references"))
<class 'griffe._internal.models.Attribute'>
```

However deep the object is, Griffe loads the entire package. It means that in all the cases above, Griffe loaded the whole `markdown` package. The model instance Griffe gives you back is therefore part of a tree that you can navigate.

## Moving up: parents

Each object holds a reference to its [`parent`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.parent> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">parent</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") (except for the top-level module, for which the parent is `None`). Shortcuts are provided to climb up directly to the parent [`module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), or the top-level [`package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). As we have seen in the [Loading chapter](<https://mkdocstrings.github.io/griffe/2.5.0/guide/users/loading/index.md>), Griffe stores all loaded modules in a modules collection; this collection can be accessed too, through the [`modules_collection`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.modules_collection> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">modules_collection</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") attribute.

## Moving down: members

To access an object's members, there are a few options:

- Access to regular members through the [`members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") attribute, which is a dictionary. The keys are member names, the values are Griffe models.

  ```
  >>> import griffe
  >>> markdown = griffe.load("markdown")
  >>> markdown.members["Markdown"]
  Alias('Markdown', 'markdown.core.Markdown')
  >>> markdown.members["core"].members["Markdown"]
  Class('Markdown', 46, 451)
  ```
- Access to both regular and inherited members through the [`all_members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.all_members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">all_members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") attribute, which is a dictionary again. See [Inherited members](<#inherited-members>).
- Convenient dictionary-like item access, thanks to the subscript syntax `[]`. With this syntax, you will not only be able to chain accesses, but also merge them into a single access by using dot-separated paths to objects:

  ```
  >>> import griffe
  >>> markdown = griffe.load("markdown")
  >>> markdown["core"]["Markdown"]  # chained access
  Class('Markdown', 46, 451)
  >>> markdown["core.Markdown"]  # merged access
  Class('Markdown', 46, 451)
  ```

  The dictionary-like item access also accepts tuples of strings. So if for some reason you don't have a string equal to `"core.Markdown"` but a tuple equal to `("core", "Markdown")` (for example obtained from splitting another string), you can use it too:

  ```
  >>> import griffe
  >>> markdown = griffe.load("markdown")
  >>> markdown[("core", "Markdown")]  # tuple access
  Class('Markdown', 46, 451)
  >>> # Due to the nature of the subscript syntax,
  >>> # you can even use implicit tuples.
  >>> markdown["core", "Markdown"]
  Class('Markdown', 46, 451)
  ```
- Less convenient, but safer access to members while the object tree is being built (while a package is still being loaded), using the [`get_member()`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.GetMembersMixin.get_member> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">get_member</span>") method.

  ```
  >>> import griffe
  >>> markdown = griffe.load("markdown")
  >>> markdown.get_member("core.Markdown")
  Class('Markdown', 46, 451)
  ```

  In particular, Griffe extensions should always use `get_member` instead of the subscript syntax `[]`. The `get_member` method only looks into regular members, while the subscript syntax looks into inherited members too (for classes), which cannot be correctly computed until a package is fully loaded (which is generally not the case when an extension is running).
- In addition to this, models provide the [`attributes`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.attributes> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">attributes</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`functions`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.functions> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">functions</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`classes`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.classes> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">classes</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`type_aliases`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.type_aliases> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">type_aliases</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") or [`modules`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.modules> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">modules</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") attributes, which return only members of the corresponding kind. These attributes are computed dynamically each time (they are Python properties).

The same way members are accessed, they can also be set:

- Dictionary-like item assignment: `markdown["thing"] = ...`, also supporting dotted-paths and string tuples. This will (re)assign only regular members: inherited members (classes only) are re-computed every time they are accessed.
- Safer method for extensions: `markdown.set_member("thing", ...)`, also supporting dotted-paths and string tuples.
- Regular member assignment: `markdown.members["thing"] = ...`. **This is not recommended, as the assigned member's `parent` attribute will not be automatically updated.**

...and deleted:

- Dictionary-like item deletion: `del markdown["thing"]`, also supporting dotted-paths and string tuples. This will delete only regular members: inherited members (classes only) are re-computed every time they are accessed.
- Safer method for extensions: `markdown.del_member("thing")`, also supporting dotted-paths and string tuples.
- Regular member deletion: `del markdown.members["thing"]`. **This is not recommended, as the [`aliases`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.aliases> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">aliases</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") attribute of other objects in the tree will not be automatically updated.**

### Inherited members

Griffe supports class inheritance, both when visiting and inspecting modules.

To access members of a class that are inherited from base classes, use the [`inherited_members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.inherited_members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">inherited_members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") attribute. Every time you access inherited members, the base classes of the given class will be resolved, then the MRO (Method Resolution Order) will be computed for these base classes, and a dictionary of inherited members will be built. Make sure to store the result in a variable to avoid re-computing it every time (you are responsible for the caching part). Also make sure to only access `inherited_members` once everything is loaded by Griffe, to avoid computing things too early. Don't try to access inherited members in extensions, while visiting or inspecting modules.

Inherited members are aliases that point at the corresponding members in parent classes. These aliases will have their [`inherited`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.inherited> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">inherited</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") attribute set to true.

**Important:** only classes from already loaded packages will be used when computing inherited members. This gives users control over how deep into inheritance to go, by pre-loading packages from which you want to inherit members. For example, if `package_c.ClassC` inherits from `package_b.ClassB`, itself inheriting from `package_a.ClassA`, and you want to load `ClassB` members only:

```
import griffe

loader = griffe.GriffeLoader()
# note that we don't load package_a
loader.load("package_b")
loader.load("package_c")
```

If a base class cannot be resolved during computation of inherited members, Griffe logs a DEBUG message.

If you want to access all members at once (both declared and inherited), use the [`all_members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.all_members> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">all_members</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") attribute. If you want to access only declared members, use the [`members`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Object</span>") attribute.

Accessing the [`attributes`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.attributes> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">attributes</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`functions`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.functions> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">functions</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`classes`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.classes> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">classes</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`type_aliases`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.type_aliases> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">type_aliases</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") or [`modules`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.modules> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">modules</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") attributes will trigger inheritance computation, so make sure to only access them once everything is loaded by Griffe. Don't try to access inherited members in extensions, while visiting or inspecting modules.

#### Limitations

Currently, there are three limitations to our class inheritance support:

1. when visiting (static analysis), some objects are not yet properly recognized as classes, for example named tuples. If you inherit from a named tuple, its members won't be added to the inherited members of the inheriting class.

   ```
   MyTuple = namedtuple("MyTuple", "attr1 attr2")


   class MyClass(MyTuple):
       ...
   ```
2. when visiting (static analysis), subclasses using the same name as one of their parent classes will prevent Griffe from computing the MRO and therefore the inherited members. To circumvent that, give a different name to your subclass:

   ```
   from package import SomeClass


   # instead of
   class SomeClass(SomeClass):
       ...


   # do
   class SomeOtherClass(SomeClass):
       ...
   ```
3. when inspecting (dynamic analysis), ephemeral base classes won't be resolved, and therefore their members won't appear in child classes. To circumvent that, assign these dynamic classes to variables:

   ```
   # instead of
   class MyClass(namedtuple("MyTuple", "attr1 attr2")):
       ...


   # do
   MyTuple = namedtuple("MyTuple", "attr1 attr2")


   class MyClass(MyTuple):
       ...
   ```

We will try to lift these limitations in the future.

## Aliases

Aliases represent indirections, such as objects imported from elsewhere, attributes, or methods inherited from parent classes. They are pointers to the object they represent. The path of the object they represent is stored in their [`target_path`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.target_path> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">target_path</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") attribute. Once they are resolved, the target object can be accessed through their [`target`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.target> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">target</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>       <small class=\"doc doc-label doc-label-writable\"><code>writable</code></small>   </span>") attribute.

Aliases can be found in objects' members. Each object can also access its own aliases (the aliases pointing at it) through its [`aliases`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.aliases> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">aliases</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") attribute. This attribute is a dictionary whose keys are the aliases paths and values are the aliases themselves.

Most of the time, aliases simply act as proxies to their target objects. For example, accessing the `docstring` of an alias will simply return the docstring of the object it targets.

Accessing fields on aliases will trigger their resolution. If they are already resolved (their `target` attribute is set to the target object), the field is returned. If they are not resolved, their target path will be looked up in the modules collection, and if it is found, the object at this location will be assigned to the alias' `target` attribute. If it isn't found, an [`AliasResolutionError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.AliasResolutionError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">AliasResolutionError</span>") exception will be raised.

Since merely accessing an alias field can raise an exception, it is often useful to check if an object is an alias before accessing its fields. There are multiple ways to check if an object is an alias:

- using the `is_alias` boolean ([`Object.is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), [`Alias.is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>")), which won't trigger resolution
- using `isinstance` to check if the object is an instance of [`Alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Alias</span>")

```
>>> import griffe
>>> load = griffe.load("griffe.load")
>>> load.is_alias
True
>>> isinstance(load, griffe.Alias)
True
```

The [`kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">kind</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") of an alias will only return [`ALIAS`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Kind.ALIAS> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">ALIAS</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") if the alias is not resolved and cannot be resolved within the current modules collection.

You can of course also catch any raised exception with a regular try/except block:

```
try:
    print(obj.source)
except griffe.AliasResolutionError:
    pass
```

To check if an alias is already resolved, you can use its [`resolved`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.resolved> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">resolved</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") attribute.

### Alias chains

Aliases can be chained. For example, if module `a` imports `X` from module `b`, which itself imports `X` from module `c`, then `a.X` is an alias to `b.X` which is an alias to `c.X`: `a.X` -\> `b.X` -\> `c.X`. To access the final target directly, you can use the [`final_target`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.final_target> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">final_target</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") attribute. Most alias properties that act like proxies actually fetch the final target rather than the next one to return the final field.

Sometimes, when a package makes use of complicated imports (wildcard imports from parents and submodules), or when runtime objects are hard to inspect, it is possible to end up with a cyclic chain of aliases. You could for example end up with a chain like `a.X` -\> `b.X` -\> `c.X` -\> `a.X`. In this case, the alias *cannot* be resolved, since the chain goes in a loop. Griffe will raise a [`CyclicAliasError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.CyclicAliasError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">CyclicAliasError</span>") when trying to resolve such cyclic chains.

Aliases chains are never partially resolved: either they are resolved down to their final target, or none of their links are resolved.

## Object kind

The kind of an object (module, class, function, attribute, type alias or alias) can be obtained in several ways.

- With the [`kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">kind</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") attribute and the [`Kind`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Kind</span>") enumeration: `obj.kind is Kind.MODULE`.
- With the [`is_kind()`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_kind> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">is_kind</span>") method:

  - `obj.is_kind(Kind.MODULE)`
  - `obj.is_kind("class")`
  - `obj.is_kind({"function", Kind.ATTRIBUTE})`

  When given a set of kinds, the method returns true if the object is of one of the given kinds.
- With the [`is_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_function</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_attribute</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), [`is_type_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_type_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_type_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), and [`is_alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_alias</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-class-attribute\"><code>class-attribute</code></small>       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") attributes.

Additionally, it is possible to check if an object is a sub-kind of module, with the following attributes:

- [`is_init_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_init_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_init_module</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), for `__init__.py` modules
- [`is_package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), for top-level packages
- [`is_subpackage`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_subpackage> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_subpackage</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), for non-top-level packages
- [`is_namespace_package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_namespace_package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_namespace_package</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), for top-level [namespace packages](<https://packaging.python.org/en/latest/guides/packaging-namespace-packages/>)
- [`is_namespace_subpackage`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_namespace_subpackage> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_namespace_subpackage</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), for non-top-level namespace packages

Finally, additional [`labels`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.labels> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">labels</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") are attached to objects to further specify their kind. The [`has_labels()`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_labels> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">has_labels</span>") method can be used to check if an object has several specific labels.

## Object location

An object is identified by its [`path`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.path> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">path</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), which is its location in the object tree. The path is composed of all the parent names and the object name, separated by dots, for example `mod.Class.meth`. This `path` is the [`canonical_path`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.canonical_path> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">canonical_path</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") on regular objects. For aliases however, the `path` is *where they are imported* while the canonical path is *where they come from*. Example:

```
# pkg1.py
from pkg2 import A as B
```

```
>>> import griffe
>>> B = griffe.load("pkg1.B")
>>> B.path
'pkg1.B'
>>> B.canonical_path
'pkg2.A'
```

### Source

Information on the actual source code of objects is available through the following attributes:

- [`filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), the absolute path to the module the object appears in, for example `~/project/src/pkg/mod.py`
- [`relative_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.relative_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), the relative path to the module, compared to the current working directory, for example `src/pkg/mod.py`
- [`relative_package_filepath`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.relative_package_filepath> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">relative_package_filepath</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), the relative path to the module, compared to the parent of the top-level package, for example `pkg/mod.py`
- [`lineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") and [`endlineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.endlineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">endlineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"), the starting and ending line numbers of the object in the source
- [`lines`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lines> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), the lines of code defining the object (or importing the alias)
- [`source`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.source> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">source</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"), the source lines concatenated as a single multiline string

Each object holds a reference to a [`lines_collection`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.lines_collection> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lines_collection</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"). Similar to the modules collection, this lines collection is a dictionary whose keys are module file-paths and values are their contents as list of lines. The lines collection is populated by the loader.

## Object visibility

Each object has fields that are related to their visibility within the API.

- [`is_public`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_public> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_public</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): whether this object is public (destined to be consumed by your users). For module-level objects, Griffe considers that the object is public if:

  - it is listed in its parent module's `__all__` attribute
  - or if its parent module does not declare `__all__`, and the object doesn't have a private name, and the object is not imported from elsewhere

  ```
  # package1/__init__.py
  from package2 import A  # not public
  from package1 import submodule  # not public

  b = 0  # public
  _c = 1  # not public
  __d = 2  # not public

  def __getattr__(name: str):  # public
      ...
  ```

  For class-level objects, Griffe considers that the object is public if the object doesn't have a private name, and the object is not imported from elsewhere.

  ```
  # package1/__init__.py
  class A:
      from package1.module import X  # not public
      from package2 import Y  # not public

      b = 0  # public
      _c = 1  # not public
      __d = 2  # not public

      def __eq__(self, other):  # public
          ...
  ```
- [`is_deprecated`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_deprecated> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_deprecated</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): whether this object is deprecated and shouldn't be used.
- [`is_special`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_special> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_special</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): whether this object has a special name like `__special__`
- [`is_private`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_private> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_private</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): whether this object has a private name like `_private` or `__private`, but not `__special__`
- [`is_class_private`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_class_private> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_class_private</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): whether this object has a class-private name like `__private` and is a member of a class

Since `is_private` only checks the name of the object, it is not mutually exclusive with `is_public`. It means an object can return true for both `is_public` and `is_private`. We invite Griffe users to mostly rely on `is_public` and `not is_public`.

It is possible to force `is_public` and `is_deprecated` to return true or false by setting the [`public`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.public> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">public</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") and [`deprecated`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.deprecated> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">deprecated</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") fields respectively. These fields are typically set by extensions that support new ways of marking objects as public or deprecated.

## Imports/exports

Modules and classes populate their [`imports`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.imports> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">imports</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") field with names that were imported from other modules. Similarly, modules populate their [`exports`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.exports> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">exports</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") field with names that were exported by being listed into the module's `__all__` attribute. Each object then provides then [`is_imported`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_imported> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_imported</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") and [`is_exported`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_exported> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_exported</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") fields, which tell if an object was imported or exported respectively. Additionally, objects also provide an [`is_wildcard_exposed`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.is_wildcard_exposed> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">is_wildcard_exposed</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") field that tells if an object is exposed to wildcard imports, i.e. will be imported when another module does `from this_module import *`.

## Docstrings

Each object has an optional [`docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") attached to it. To check whether it has one without comparing against `None`, the two following fields can be used:

- [`has_docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstring</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): whether this object has a docstring (even empty)
- [`has_docstrings`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.has_docstrings> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">has_docstrings</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): same thing, but recursive; whether this object or any of its members has a docstring (even empty)

[Docstrings](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#griffe.Docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Docstring</span>") provide their cleaned-up [`value`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#griffe.Docstring.value> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">value</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") (de-indented string, stripped from leading and trailing newlines), as well as their starting and ending line numbers with [`lineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#griffe.Docstring.lineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">lineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") and [`endlineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#griffe.Docstring.endlineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">endlineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>").

Docstrings can be parsed against several [docstring-styles](<https://mkdocstrings.github.io/griffe/2.5.0/reference/docstrings/index.md>), which are micro-formats that allow documenting things such as parameters, returned values, raised exceptions, etc..

When loading a package, it is possible to specify the docstring style to attach to every docstring (see the `docstring_parser` parameter of [`griffe.load`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/loaders/index.md#griffe.load> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">load</span>")). Accessing the [`parsed`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#griffe.Docstring.parsed> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">parsed</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-cached\"><code>cached</code></small>       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>") field of a docstring will use this style to parse the docstring and return a list of [docstring sections](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#advanced-api-sections>). Each section has a `value` whose shape depends on the section kind. For example, parameter sections have a list of parameter representations as value, while a text section only has a string as value.

After a package is loaded, it is still possible to change the style used for specific docstrings by either overriding their [`parser`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#griffe.Docstring.parser> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">parser</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") and [`parser_options`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#griffe.Docstring.parser_options> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">parser_options</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") attributes, or by calling their [`parse()`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#griffe.Docstring.parse> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">parse</span>") method with a different style:

```
>>> import griffe
>>> markdown = griffe.load("markdown", docstring_parser="google")
>>> markdown["Markdown"].docstring.parse("numpy")
[...]
```

Do note, however, that the `parsed` attribute is cached, and won't be reset when overriding the `parser` or `parser_options` values.

Docstrings have a [`parent`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#griffe.Docstring.parent> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">parent</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>") field too, that is a reference to their respective module, class, function, attribute or type alias.

## Model-specific fields

Models have most fields in common, but also have specific fields.

### Modules

- [`imports_future_annotations`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/module/index.md#griffe.Module.imports_future_annotations> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">imports_future_annotations</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): Whether the module imports [future annotations](<https://peps.python.org/pep-0563/>), which changes the way we parse type annotations.
- [`overloads`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/module/index.md#griffe.Module.overloads> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">overloads</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): A dictionary to store overloads for module-level functions.

### Classes

- [`bases`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class.bases> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">bases</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): A list of class bases in the form of [expressions](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.Expr> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Expr</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-dataclass\"><code>dataclass</code></small>   </span>").
- [`resolved_bases`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class.resolved_bases> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">resolved_bases</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): A list of class bases, in the form of [Class](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Class</span>") objects. Only the bases that were loaded are returned, the others are discarded.
- [`mro()`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class.mro> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">mro</span>"): A method to compute the Method Resolution Order in the form of a list of [Class](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Class</span>") objects.
- [`overloads`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class.overloads> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">overloads</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): A dictionary to store overloads for class-level methods.
- [`decorators`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class.decorators> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">decorators</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The [decorators](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Decorator> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Decorator</span>") applied to the class.
- [`parameters`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class.parameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">parameters</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): The [parameters](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Parameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Parameters</span>") of the class' `__init__` method, if any.
- [`type_parameters`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class.type_parameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">type_parameters</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The [type parameters](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.TypeParameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">TypeParameters</span>") of the class.

### Functions

- [`decorators`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function.decorators> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">decorators</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The [decorators](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Decorator> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Decorator</span>") applied to the function.
- [`overloads`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function.overloads> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">overloads</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The overloaded signatures of the function.
- [`parameters`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function.parameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">parameters</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The [parameters](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Parameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Parameters</span>") of the function.
- [`returns`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function.returns> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">returns</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The type annotation of the returned value, in the form of an [expression](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.Expr> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Expr</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-dataclass\"><code>dataclass</code></small>   </span>"). The `annotation` field can also be used, for compatibility with attributes.
- [`type_parameters`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function.type_parameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">type_parameters</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The [type parameters](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.TypeParameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">TypeParameters</span>") of the function.

### Attributes

- [`annotation`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/attribute/index.md#griffe.Attribute.annotation> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">annotation</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The type annotation of the attribute, in the form of an [expression](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.Expr> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Expr</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-dataclass\"><code>dataclass</code></small>   </span>").
- [`value`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/attribute/index.md#griffe.Attribute.value> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">value</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The value of the attribute, in the form of an [expression](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.Expr> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Expr</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-dataclass\"><code>dataclass</code></small>   </span>").
- [`deleter`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/attribute/index.md#griffe.Attribute.deleter> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">deleter</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The property deleter.
- [`setter`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/attribute/index.md#griffe.Attribute.setter> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">setter</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The property setter.

### Type aliases

- [`value`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/type_alias/index.md#griffe.TypeAlias.value> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">value</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The value of the type alias, in the form of an [expression](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.Expr> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Expr</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-dataclass\"><code>dataclass</code></small>   </span>").
- [`type_parameters`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/type_alias/index.md#griffe.TypeAlias.type_parameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">type_parameters</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The [type parameters](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.TypeParameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">TypeParameters</span>") of the type alias.

### Alias

- [`alias_lineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.alias_lineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">alias_lineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The alias line number (where the object is imported).
- [`alias_endlineno`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.alias_endlineno> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">alias_endlineno</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The alias ending line number (where the object is imported).
- [`target`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.target> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">target</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>       <small class=\"doc doc-label doc-label-writable\"><code>writable</code></small>   </span>"): The alias target (a module, class, function or attribute).
- [`target_path`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.target_path> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">target_path</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-instance-attribute\"><code>instance-attribute</code></small>   </span>"): The path of the alias target, as a string.
- [`wildcard`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.wildcard> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">wildcard</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-property\"><code>property</code></small>   </span>"): Whether this alias represents a wildcard import, and if so from which module.
- [`resolve_target()`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias.resolve_target> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">resolve_target</span>"): A method that resolves the target when called.

## Expressions

When parsing source code, Griffe builds enhanced ASTs for type annotations, decorators, parameter defaults, attribute values, etc.

These "expressions" are very similar to what Python's [ast](<https://docs.python.org/3/library/ast.html#module-ast>) module gives you back when parsing source code, with a few differences: attributes like `a.b.c.` are flattened, and names like `a` have a parent object attached to them, a Griffe object, allowing to resolve this name to its full path given the scope of its parent.

You can write some code below and print annotations or attribute values with [Rich](<https://rich.readthedocs.io/en/stable/>)'s pretty printer to see how expressions look like.

Editor (session: default)Run

```
from griffe import temporary_visited_module
from rich.pretty import pprint

code = """
    from dataclasses import dataclass
    from random import randint

    @dataclass
    class Bar:
        baz: int

    def get_some_baz() -> int:
        return randint(0, 10)

    foo: Bar = Bar(baz=get_some_baz())
"""

with temporary_visited_module(code) as module:
    pprint(module["foo"].annotation)
    pprint(module["foo"].value)
```

OutputClear

```
```

Ultimately, these expressions are what allow downstream tools such as [mkdocstrings' Python handler](<https://mkdocstrings.github.io/python>) to render cross-references to every object it knows of, coming from the current code base or loaded from object inventories (objects.inv files).

During static analysis, these expressions also allow analyzing decorators, dataclass fields, and many more things in great detail, and in a robust manner, to build third-party libraries support in the form of [Griffe extensions](<https://mkdocstrings.github.io/griffe/2.5.0/guide/users/extending/index.md>).

To learn more about expressions, read their [API reference](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md>).

### Modernization

The Python language keeps evolving, and often library developers must continue supporting a few minor versions of Python. Therefore they cannot use some features that were introduced in the latest versions.

Yet this doesn't mean they can't enjoy latest features in their own docs: Griffe allows to "modernize" expressions, for example by replacing `typing.Union` with PEP 604 type unions `|`. Thanks to this, downstream tools like [mkdocstrings](<https://mkdocstrings.github.io/python>) can automatically transform type annotations into their modern equivalent. This improves consistency in your docs, and shows users how to use your code with the latest features of the language.

To modernize an expression, simply call its [`modernize()`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.Expr.modernize> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">modernize</span>") method. It returns a new, modernized expression. Some parts of the expression might be left unchanged, so be careful if you decide to mutate them.

Modernizations applied:

- `typing.Dict[A, B]` becomes `dict[A, B]`
- `typing.List[A]` becomes `list[A]`
- `typing.Set[A]` becomes `set[A]`
- `typing.Tuple[A]` becomes `tuple[A]`
- `typing.Union[A, B]` becomes `A | B`
- `typing.Optional[A]` becomes `A | None`

## Next steps

In this chapter we saw many of the fields that compose our models, and how and why to use them. Now you might be interested in [extending](<https://mkdocstrings.github.io/griffe/2.5.0/guide/users/extending/index.md>) or [serializing](<https://mkdocstrings.github.io/griffe/2.5.0/guide/users/serializing/index.md>) the API data, or [checking for API breaking changes](<https://mkdocstrings.github.io/griffe/2.5.0/guide/users/checking/index.md>).
