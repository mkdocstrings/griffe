# Supporting custom decorators

Griffe aims to support the Python language itself, as well as its standard library. It means that built-in objects and objects from the standard library that can be used or are often used as decorators, should be supported natively or through official extensions, for example `@property`, `@functools.cache`, `@warnings.deprecated`, etc.

Custom decorators however (the ones you define in your code-base) won't be supported by default, at least statically (dynamic analysis might be able to support them), because Griffe doesn't try to infer anything more than the obvious. Griffe is not a type-checker and so doesn't have the same inference abilities.

Therefore, to support your own decorators (at least statically), you have to write Griffe extensions. Don't worry, extensions that support custom decorators are generally super easy to write.

---

Lets assume we have a decorator whose path is `my_package.utils.enhance`. It is used throughout our code base like so:

```
from my_package.utils import enhance

@enhance
def my_function() -> ...:
    ...
```

Start by creating an extensions module (a simple Python file) somewhere in your repository, if you don't already have one. Within it, create an extension class:

```
import griffe


class MyDecorator(griffe.Extension):
    """An extension to support my decorator."""
```

Now we can declare the [`on_instance`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/extensions/index.md#griffe.Extension.on_instance> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">on_instance</span>") hook, which receives any kind of Griffe object ([`Module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/module/index.md#griffe.Module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Module</span>"), [`Class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Class</span>"), [`Function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Function</span>"), [`Attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/attribute/index.md#griffe.Attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Attribute</span>"), [`TypeAlias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/type_alias/index.md#griffe.TypeAlias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">TypeAlias</span>")), or we could use a kind-specific hook such as [`on_module_instance`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/extensions/index.md#griffe.Extension.on_module_instance> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">on_module_instance</span>"), [`on_class_instance`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/extensions/index.md#griffe.Extension.on_class_instance> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">on_class_instance</span>"), [`on_function_instance`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/extensions/index.md#griffe.Extension.on_function_instance> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">on_function_instance</span>"), [`on_attribute_instance`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/extensions/index.md#griffe.Extension.on_attribute_instance> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">on_attribute_instance</span>") and [`on_type_alias_instance`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/extensions/index.md#griffe.Extension.on_type_alias_instance> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">on_type_alias_instance</span>"). For example, if you know your decorator is only ever used on class declarations, it would make sense to use `on_class_instance`.

For the example, lets use the `on_function_instance` hook, which receives `Function` instances.

```
import griffe


class MyDecorator(griffe.Extension):
    """An extension to support my decorator."""

    def on_function_instance(self, *, func: griffe.Function, **kwargs) -> None:
        ...
```

In this hook, we check if our function is decorated with our custom decorator:

```
import griffe


class MyDecorator(griffe.Extension):
    """An extension to support my decorator."""

    def on_function_instance(self, *, func: griffe.Function, **kwargs) -> None:
        for decorator in func.decorators:
            if decorator.callable_path == "my_package.utils.enhance":
                ...  # Update the function attributes.
```

Now all that is left to do is to actually write the code that updates the function according to what the decorator is doing. We could update the function's docstring, or its return type, or its parameters: it all depends on your decorator and what it does to the objects it decorates. Check out the [API reference for function objects](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Function</span>") to see what data this object stores.
