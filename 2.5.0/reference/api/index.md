# griffe

Griffe library package.

Signatures for entire Python programs. Extract the structure, the frame, the skeleton of your project, to generate API documentation or find breaking changes in your API.

The entirety of the library API is exposed here, in the top-level `griffe` module.

All messages written to standard output or error are logged using the `logging` module. Our logger's name is set to `"griffe"` and is public (you can rely on it). You can obtain the logger from the standard `logging` module: `logging.getLogger("griffe")`. Actual logging messages are not part of the public API (they might change without notice).

Raised exceptions throughout the package are part of the public API (you can rely on them). Their actual messages are not part of the public API (they might change without notice). The string representation of enumeration values is not part of the public API and might change without notice. Their `name` and `value` attributes are public and stable.

The following paragraphs will help you discover the package's content.

### Loaders

To load API data, Griffe provides several high-level functions.

- [`griffe.load`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/loaders/index.md#griffe.load> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">load</span>"): Load and return a Griffe object.
- [`griffe.load_git`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/loaders/index.md#griffe.load_git> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">load_git</span>"): Load and return a module from a specific Git reference.
- [`griffe.load_pypi`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/loaders/index.md#griffe.load_pypi> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">load_pypi</span>"): Load and return a module from a specific package version downloaded using pip.

### Models

The data loaded by Griffe is represented by several classes.

- [`griffe.Module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/module/index.md#griffe.Module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Module</span>"): The class representing a Python module.
- [`griffe.Class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/class/index.md#griffe.Class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Class</span>"): The class representing a Python class.
- [`griffe.Function`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Function> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Function</span>"): The class representing a Python function or method.
- [`griffe.Attribute`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/attribute/index.md#griffe.Attribute> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Attribute</span>"): The class representing a Python attribute.
- [`griffe.Alias`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/alias/index.md#griffe.Alias> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Alias</span>"): This class represents an alias, or indirection, to an object declared in another module.

Additional classes are available to represent other concepts.

- [`griffe.Decorator`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Decorator> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Decorator</span>"): This class represents a decorator.
- [`griffe.Parameters`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Parameters> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Parameters</span>"): This class is a container for parameters.
- [`griffe.Parameter`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/function/index.md#griffe.Parameter> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Parameter</span>"): This class represent a function parameter.

### Agents

Griffe is able to analyze code both statically and dynamically, using the following "agents". However most of the time you will only need to use the loaders above.

- [`griffe.visit`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/agents/index.md#griffe.visit> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">visit</span>"): Parse and visit a module file.
- [`griffe.inspect`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/agents/index.md#griffe.inspect> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">inspect</span>"): Inspect a module.

### Serializers

Griffe can serizalize data to dictionary and JSON.

- [`griffe.Object.as_json`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.as_json> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">as_json</span>")
- [`griffe.Object.from_json`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/models/index.md#griffe.Object.from_json> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-method\"></code>            <span class=\"doc doc-object-name doc-function-name\">from_json</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-classmethod\"><code>classmethod</code></small>   </span>")
- [`griffe.JSONEncoder`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/serializers/index.md#griffe.JSONEncoder> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">JSONEncoder</span>"): JSON encoder for Griffe objects.
- [`griffe.json_decoder`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/serializers/index.md#griffe.json_decoder> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">json_decoder</span>"): JSON decoder for Griffe objects.

### API checks

Griffe can compare two versions of the same package to find breaking changes.

- [`griffe.find_breaking_changes`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/checks/index.md#griffe.find_breaking_changes> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">find_breaking_changes</span>"): Find breaking changes between two versions of the same API.
- [`griffe.Breakage`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/checks/index.md#griffe.Breakage> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Breakage</span>"): Breakage classes can explain what broke from a version to another.

### Extensions

Griffe supports extensions. You can create your own extension by subclassing the `griffe.Extension` class.

- [`griffe.load_extensions`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/extensions/index.md#griffe.load_extensions> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">load_extensions</span>"): Load configured extensions.
- [`griffe.Extension`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/extensions/index.md#griffe.Extension> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Extension</span>"): Base class for Griffe extensions.

### Docstrings

Griffe can parse docstrings into structured data.

Main class:

- [`griffe.Docstring`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/models/index.md#griffe.Docstring> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Docstring</span>"): This class represents docstrings.

Docstring section and element classes all start with `Docstring`.

Docstring parsers:

- [`griffe.parse`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/parsers/index.md#griffe.parse> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">parse</span>"): Parse the docstring.
- [`griffe.parse_auto`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/parsers/index.md#griffe.parse_auto> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">parse_auto</span>"): Parse a docstring by automatically detecting the style it uses.
- [`griffe.parse_google`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/parsers/index.md#griffe.parse_google> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">parse_google</span>"): Parse a Google-style docstring.
- [`griffe.parse_numpy`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/parsers/index.md#griffe.parse_numpy> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">parse_numpy</span>"): Parse a Numpydoc-style docstring.
- [`griffe.parse_sphinx`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/docstrings/parsers/index.md#griffe.parse_sphinx> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">parse_sphinx</span>"): Parse a Sphinx-style docstring.

### Exceptions

Griffe uses several exceptions to signal errors.

- [`griffe.GriffeError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.GriffeError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">GriffeError</span>"): The base exception for all Griffe errors.
- [`griffe.LoadingError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.LoadingError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">LoadingError</span>"): Exception for loading errors.
- [`griffe.NameResolutionError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.NameResolutionError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">NameResolutionError</span>"): Exception for names that cannot be resolved in a object scope.
- [`griffe.UnhandledEditableModuleError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.UnhandledEditableModuleError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">UnhandledEditableModuleError</span>"): Exception for unhandled editables modules, when searching modules.
- [`griffe.UnimportableModuleError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.UnimportableModuleError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">UnimportableModuleError</span>"): Exception for modules that cannot be imported.
- [`griffe.AliasResolutionError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.AliasResolutionError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">AliasResolutionError</span>"): Exception for aliases that cannot be resolved.
- [`griffe.CyclicAliasError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.CyclicAliasError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">CyclicAliasError</span>"): Exception raised when a cycle is detected in aliases.
- [`griffe.LastNodeError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.LastNodeError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">LastNodeError</span>"): Exception raised when trying to access a next or previous node.
- [`griffe.RootNodeError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.RootNodeError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">RootNodeError</span>"): Exception raised when trying to use siblings properties on a root node.
- [`griffe.BuiltinModuleError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.BuiltinModuleError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">BuiltinModuleError</span>"): Exception raised when trying to access the filepath of a builtin module.
- [`griffe.ExtensionError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.ExtensionError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">ExtensionError</span>"): Base class for errors raised by extensions.
- [`griffe.ExtensionNotLoadedError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.ExtensionNotLoadedError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">ExtensionNotLoadedError</span>"): Exception raised when an extension could not be loaded.
- [`griffe.GitError`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/exceptions/index.md#griffe.GitError> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">GitError</span>"): Exception raised for errors related to Git.

## Expressions

Griffe stores snippets of code (attribute values, decorators, base class, type annotations) as expressions. Expressions are basically abstract syntax trees (AST) with a few differences compared to the nodes returned by [`ast`](<https://docs.python.org/3/library/ast.html#module-ast>). Griffe provides a few helpers to extract expressions from regular AST nodes.

- [`griffe.get_annotation`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.get_annotation> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">get_annotation</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-module-attribute\"><code>module-attribute</code></small>   </span>"): Get a type annotation as expression.
- [`griffe.get_base_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.get_base_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">get_base_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-module-attribute\"><code>module-attribute</code></small>   </span>"): Get a base class as expression.
- [`griffe.get_class_keyword`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.get_class_keyword> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">get_class_keyword</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-module-attribute\"><code>module-attribute</code></small>   </span>"): Get a class keyword as expression.
- [`griffe.get_condition`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.get_condition> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">get_condition</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-module-attribute\"><code>module-attribute</code></small>   </span>"): Get a condition as expression.
- [`griffe.get_expression`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.get_expression> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">get_expression</span>"): Get an expression from an AST node.
- [`griffe.safe_get_annotation`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.safe_get_annotation> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">safe_get_annotation</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-module-attribute\"><code>module-attribute</code></small>   </span>"): Get a type annotation as expression, safely (returns `None` on error).
- [`griffe.safe_get_base_class`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.safe_get_base_class> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">safe_get_base_class</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-module-attribute\"><code>module-attribute</code></small>   </span>"): Get a base class as expression, safely (returns `None` on error).
- [`griffe.safe_get_class_keyword`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.safe_get_class_keyword> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">safe_get_class_keyword</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-module-attribute\"><code>module-attribute</code></small>   </span>"): Get a class keyword as expression, safely (returns `None` on error).
- [`griffe.safe_get_condition`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.safe_get_condition> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">safe_get_condition</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-module-attribute\"><code>module-attribute</code></small>   </span>"): Get a condition as expression, safely (returns `None` on error).
- [`griffe.safe_get_expression`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.safe_get_expression> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">safe_get_expression</span>"): Get an expression from an AST node, safely (returns `None` on error).

The base class for expressions.

- [`griffe.Expr`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/expressions/index.md#griffe.Expr> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-class\"></code>            <span class=\"doc doc-object-name doc-class-name\">Expr</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-dataclass\"><code>dataclass</code></small>   </span>")

Expression classes all start with `Expr`.

## Loggers

If you want to log messages from extensions, get a logger with `get_logger`. The `logger` attribute is used by Griffe itself. You can use it to temporarily disable Griffe logging.

- [`griffe.logger`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/loggers/index.md#griffe.logger> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-attribute\"></code>            <span class=\"doc doc-object-name doc-attribute-name\">logger</span>     <span class=\"doc doc-labels\">       <small class=\"doc doc-label doc-label-module-attribute\"><code>module-attribute</code></small>   </span>"): Our global logger, used throughout the library.
- [`griffe.get_logger`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/loggers/index.md#griffe.get_logger> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">get_logger</span>"): Create and return a new logger instance.

## Helpers

To test your Griffe extensions, or to load API data from code in memory, Griffe provides the following helpers.

- [`griffe.temporary_pyfile`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/helpers/index.md#griffe.temporary_pyfile> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">temporary_pyfile</span>"): Create a Python file containing the given code in a temporary directory.
- [`griffe.temporary_pypackage`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/helpers/index.md#griffe.temporary_pypackage> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">temporary_pypackage</span>"): Create a package containing the given modules in a temporary directory.
- [`griffe.temporary_visited_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/helpers/index.md#griffe.temporary_visited_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">temporary_visited_module</span>"): Create and visit a temporary module with the given code.
- [`griffe.temporary_visited_package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/helpers/index.md#griffe.temporary_visited_package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">temporary_visited_package</span>"): Create and visit a temporary package.
- [`griffe.temporary_inspected_module`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/helpers/index.md#griffe.temporary_inspected_module> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">temporary_inspected_module</span>"): Create and inspect a temporary module with the given code.
- [`griffe.temporary_inspected_package`](<https://mkdocstrings.github.io/griffe/2.5.0/reference/api/helpers/index.md#griffe.temporary_inspected_package> "<code class=\"doc-symbol doc-symbol-heading doc-symbol-function\"></code>            <span class=\"doc doc-object-name doc-function-name\">temporary_inspected_package</span>"): Create and inspect a temporary package.
